from langchain.tools import tool
import requests
from dotenv import load_dotenv
import os
from langchain_community.utilities import GoogleSerperAPIWrapper
load_dotenv()
from rich import print
from bs4 import BeautifulSoup
from readability import Document
import trafilatura
import re
import streamlit as st

# tavily=TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
search = GoogleSerperAPIWrapper(
    k=5,
    gl="np",
    hl="en"
    # serper_api_key=st.secrets["SERPER_API_KEY"]
)
@tool
def websearch(query:str)->str:
    """Search the web for recent and reliable information on a topic. 
    returns titles , URLS and  sinppets """

    results=search.results(query=query)
    
    out=[]
    for r in results.get('organic',[]):
        out.append({
            'title':r.get("title"),
            'url':r.get("link"),
            'snippet':r.get("snippet")
        })
        # tavily search ko lagi
        # out.append(
        #     f"title:{r['title']} \nURL:{r['link']}\nsnippet:{r['content'][:300]}\n"
        # )
    return str(out)


@tool
def scrape_url(url:str)->str:
    """Scrape a webpage url and extract it readable text content."""

    headers = { # who is accessing the website for scrapping bot person ..
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0 Safari/537.36"
            ),
            "Accept-Language": "en-US,en;q=0.9",
            "Referer": "https://www.google.com/",
            }
    try:

        response=requests.get(url,headers=headers,timeout=15)
        response.raise_for_status()

        html=response.text # extract html as string


        # step 1 trafilatura(best for articles and blogs) # first extraction method 


        extracted=trafilatura.extract(
            html,
            include_comments=False,
            include_tables=False
        )

        # check for words extracted is of valid len and not to small if not than use another extraction method below

        if extracted and len(extracted.strip())>200:
            cleaned=re.sub(r'\s+', ' ', extracted)
            return cleaned[:5000] # function stops if the whole if block is true and return somthing

        # readability (if first strategy fails we use this method)

        doc=Document(html) # identifies the main content of webpage 
        clean_html=doc.summary() 
        
        # but gives us the raw html code with text 
        # thats  why we use beautifulsoup

        soup=BeautifulSoup(clean_html,"html.parser") #BeautifulSoup converts that HTML into a structure you can navigate.

        # now  remove unnecessary tags
        for tag in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "aside",
            "form"
        ]):
            tag.decompose()

        text=soup.get_text(separator=" ",strip=True) # converts html into reaadable texts 

        if text and len(text.strip())>200:
             cleaned = re.sub(r'\s+', ' ', text) # removes whitespaces
             return cleaned[:5000]


        # strategy 3 fallback full page extraction
        soup=BeautifulSoup(html,"html.parser") # original html from webpage

        for tag in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "aside",
            "form"

        ]):
            tag.decompose()

        text=soup.get_text(separator=" ",strip=True)

          
        
        cleaned = re.sub(r'\s+', ' ', text)
        if cleaned:     
            return cleaned[:5000]

        return "could not extract meaningful content from the page"

    except requests.exceptions.Timeout:
        return "Request timed out while scraping the URL."

    except requests.exceptions.HTTPError as e:
        return f"HTTP error occurred: {str(e)}"

    except Exception as e:
        return f"Could not scrape URL: {str(e)}"