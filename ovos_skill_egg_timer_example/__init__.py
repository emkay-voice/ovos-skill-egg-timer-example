# Egg timer – made with Emkay Blocks (https://blocks.emkay.ai).
# The blocks are in blocks.json in the repository; open it in Emkay Blocks to change them.
from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill


class EggTimerSkill(OVOSSkill):
    @intent_handler("start_the_egg_timer.intent")
    def handle_start_the_egg_timer(self, message):
        self.speak_dialog("say_1")
        self.schedule_event(self._in_minutes, float(5) * 60, name="_in_minutes")

    def _in_minutes(self, message=None):
        self.speak_dialog("say_2")
