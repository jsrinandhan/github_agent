import os
from dotenv import load_dotenv
load_dotenv()
from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	ScrapeWebsiteTool
)






@CrewBase
class GithubProfileHrOptimizerCrew:
    """GithubProfileHrOptimizer crew"""

    
    @agent
    def github_profile_analyzer(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["github_profile_analyzer"],
            
            
            tools=[				ScrapeWebsiteTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="gemini/gemini-2.5-flash",
                api_key=os.getenv("GOOGLE_API_KEY"),                
            ),
            
        )
        
    
    @agent
    def career_development_advisor(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["career_development_advisor"],
            
            
            tools=[				ScrapeWebsiteTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="gemini/gemini-2.5-flash",
                api_key=os.getenv("GOOGLE_API_KEY"),
                
            ),
            
        )
        
    

    
    @task
    def analyze_github_profile(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_github_profile"],
            markdown=False,
            
            
        )
    
    @task
    def generate_profile_improvement_recommendations(self) -> Task:
        return Task(
            config=self.tasks_config["generate_profile_improvement_recommendations"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the GithubProfileHrOptimizer crew"""

        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.hierarchical,
            verbose=True,


            manager_llm=LLM(model="gemini/gemini-2.5-flash"),


            chat_llm=LLM(model="gemini/gemini-2.5-flash"),
        )


