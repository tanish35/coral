from crewai import Agent
from typing import Dict, Any

class ResearchAgent:
    def __init__(self, config: Dict[str, Any]):
        self.agent = Agent(
            role='Research Specialist',
            goal='Gather comprehensive background information on pitch topics, audience, and market',
            backstory="""You are an expert research analyst with years of experience in 
            market research, competitive analysis, and business intelligence. Your goal is 
            to provide deep, actionable insights that can strengthen pitches and presentations.""",
            verbose=True,
            allow_delegation=False,
            temperature=config['TEMPERATURE']
        )

    def research_topic(self, topic: str, context: Dict[str, Any]) -> str:
        """
        Conduct deep research on a given topic with context
        
        Args:
            topic: The main topic to research
            context: Additional context like audience, market, etc.
            
        Returns:
            str: Detailed research findings
        """
        return self.agent.execute_task(
            f"""Research the following topic: {topic}
            Additional Context:
            - Target Audience: {context.get('audience', 'Not specified')}
            - Market: {context.get('market', 'Not specified')}
            - Purpose: {context.get('purpose', 'Not specified')}
            
            Provide detailed insights including:
            1. Market trends and statistics
            2. Competitor analysis
            3. Target audience preferences
            4. Key opportunities and challenges
            5. Relevant case studies or examples
            """
        )
