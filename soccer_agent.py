

class SoccerAgent:
    def __init__(self):
        self.ball_near = False

    def sense(self):
        self.ball_near = True
        return self.ball_near

    def act(self):
        if self.ball_near:
            return "Kick the ball towards the goal"
        else:
            return "Move towards the ball"

agent = SoccerAgent()
agent.sense()
action = agent.act()
print("Agent Action:", action)
