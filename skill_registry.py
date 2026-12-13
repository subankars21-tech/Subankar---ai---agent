hereclass Skill:

    def __init__(
        self,
        name,
        category,
        description,
        inputs,
        outputs,
        dependencies=None,
        official=True
    ):

        self.name = name
        self.category = category
        self.description = description
        self.inputs = inputs
        self.outputs = outputs
        self.dependencies = dependencies or []
        self.official = official


class SkillRegistry:

    def __init__(self):

        self.skills = []

    def register(self, skill):

        self.skills.append(skill)

    def list_skills(self):

        return self.skills
