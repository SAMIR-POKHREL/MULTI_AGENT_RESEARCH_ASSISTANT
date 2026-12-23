from ..agents.agents import build_reader_agent,build_search_agent,critic_chain,writer_chain

def research_pipeline(topic:str)->dict:
    state={} # memory something like that

    #search agent working
    print("\n"+"="*50)
    print("step - 1 search agent is working ........... ")
    print("="*50)

    search_agent=build_search_agent()
    search_result=search_agent.invoke({
        "messages":[{"role":"user","content":f"find recent , reliable and detailed information about :{topic}"}]
    })

    state['search_results']=search_result['messages'][-1].content
    print("\n search  result ",state['search_results'])



    # reader agent
    print("\n"+"="*50)
    print("step - 2 search agent is working ........... ")
    print("\n"+"="*50)

    reader_agent=build_reader_agent()

    reader_result=reader_agent.invoke({
        "messages":[{"role":"user","content":f"Based on the following search results about {topic}"
        f"pick the most relevant URL and scrape it for deeper content.\n\n,"
        f"Search Results:\n{state['search_results'][:800]}"}]
    })

    state['scraped_results']=reader_result['messages'][-1].content

    print("\n Scrapped content: \n ",state['scraped_results'])


    # writer chain
    print("\n"+"="*50)
    print("step - 3 search agent is working ........... ")
    print("\n"+"="*50)


    research_combined=(
        f"SEARCH RESULTS: \n {state['search_results']}\n\n"
        f"DETAILED SCRAPED CONTENT : \n{state['scraped_results']}"
    )

    state['report']=writer_chain.invoke({
        "topic":topic,
        "research":research_combined
    })


    print("\n Final Report \n",state["report"])

    # critic chain
    print("\n"+"="*50)
    print("step - 3 search agent is working ........... ")
    print("\n"+"="*50)

    state['feedback']=critic_chain.invoke({
        "report":state['report']
    })
    print("\n critic report \n",state['feedback'])

    return state