import collections
try:
    collections.Mapping
except AttributeError:
    import collections.abc
    collections.Mapping = collections.abc.Mapping

# To get Experta running, you need to define three things: Facts (the data), a 
# KnowledgeEngine (the brain), and Rules (the logic).

from experta import *

# Facts are the data that the engine will use to make decisions. They are 
# defined as classes that inherit from the Fact class.

# 1. Define the 'Facts' (The symptoms we are looking for)
class Symptom(Fact):
    """Information about the computer's state."""
    pass

class DiagnosisFound(Fact):
    """Indicates that a diagnosis has been found."""
    pass


# 2. Build the 'Brain' (The Knowledge Engine)
# Define the 'Rules' (The logic to diagnose the problem)
# The rules are defined as methods in the KnowledgeEngine class, decorated with @Rule.

class MaintenanceBot(KnowledgeEngine):
    
    # Rule: If the power light is off
    @Rule(Symptom(power_light='off'))
    def rule_no_power(self):
        print("\n[DIAGNOSIS]: Check the power cable and the PSU switch on the back.")
        self.declare(DiagnosisFound(match=True))

    # Rule: If the power is on but there are 3 beeps
    @Rule(AND(Symptom(power_light='on'), 
              Symptom(beep_count=3)))
    def rule_ram_fault(self):
        print("\n[DIAGNOSIS]: 3 beeps usually indicate a RAM failure. Try reseating the sticks.")
        self.declare(DiagnosisFound(match=True))

    # Rule: If the screen is black but power is on
    @Rule(Symptom(power_light='on'), Symptom(screen='black'))
    def rule_gpu_issue(self):
        print("\n[DIAGNOSIS]: Check the HDMI/DisplayPort cable or the Monitor power.")
        self.declare(DiagnosisFound(match=True))
    
    # Rule: If there are clicking noises and the performance is slow
    @Rule(AND(Symptom(noise_type='mechanical'), Symptom(performance='slow')))
    def rule_hdd_failure(self):
        print("\n[DIAGNOSIS]: If the computer is making clicking noises, it could be a hard drive failure.")
        self.declare(DiagnosisFound(match=True))

    # Rule: Random shutdowns and hot case temperature
    @Rule(AND(Symptom(shutdown='under_load'), Symptom(case_temp=True)))
    def rule_overheating(self):
        print("\n[DIAGNOSIS]: If the computer is shutting down randomly, it could be overheating. Check the fans and clean out dust.")
        self.declare(DiagnosisFound(match=True))

    # Rule: Loud fans or burning smell
    @Rule(OR(Symptom(fan_noise='high'), Symptom(smell='burning')))
    def rule_heat_warning(self):
        print("\n[DIAGNOSIS]: If the fans are running loudly or you smell burning, it could be a heat issue. Check for dust and ensure proper ventilation.")
        self.declare(DiagnosisFound(match=True))

    # Rule: No lights but cables are secured
    @Rule(AND(Symptom(lights='none'),  Symptom(cables_secured=True)))
    def rule_psu_failure(self):
        print("\n[DIAGNOSIS]: If there are no lights and all cables are secured, it could be a PSU failure. Consider testing with a different power supply.")
        self.declare(DiagnosisFound(match=True))

    # Rule: Bulging Capacitors
    @Rule(Symptom(visible_damage='bulging_capacitors'))
    def rule_motherboard_damage(self):
        print("\n[DIAGNOSIS]: If you see bulging capacitors on the motherboard, it indicates physical damage. The motherboard may need to be replaced.")
        self.declare(DiagnosisFound(match=True))

    # Rule: System Sluggishness
    @Rule(AND(Symptom(apps_open='multiple'), Symptom(startup_speed='slow')))
    def rule_sluggishness(self):
        print("\n[DIAGNOSIS]: If the computer is slow when opening multiple applications, it could be a sign of insufficient RAM or a failing hard drive. Consider upgrading RAM or checking the hard drive health.")
        self.declare(DiagnosisFound(match=True))

    # Rule: BSOD after Driver Update
    @Rule(AND(Symptom(bsod_occurred=True), Symptom(after_driver_update=True)))
    def rule_bsod_driver(self):
        print("\n[DIAGNOSIS]: If you are experiencing BSODs after a driver update, it could be a compatibility issue. Try rolling back the driver or updating to the latest version.")
        self.declare(DiagnosisFound(match=True))

    # Rule: Malware Infection
    @Rule(AND(Symptom(performance='erratic'), Symptom(unknown_programs=True)))
    def rule_malware(self):
        print("\n[DIAGNOSIS]: If the computer's performance is erratic and you notice unknown programs running, it could be a malware infection. Run a full antivirus scan and consider using anti-malware tools.")
        self.declare(DiagnosisFound(match=True))

    @Rule(NOT(DiagnosisFound(match=True)), salience=-1000)
    def unknown_issue(self):
        print("\n[DIAGNOSIS]: The symptoms provided do not match any known issues.")

# # Simulating user input: Power is ON, but we hear 3 beeps
# engine.declare(Symptom(power_light='on'))
# engine.declare(Symptom(screen='black'))
# # engine.declare(Symptom(beep_count=3))

# engine.run()  # Executes the logic

# -- Interactive Input Logic ---
def get_user_input():
    engine = MaintenanceBot()
    engine.reset()    # Prepares the engine

    print("--- Computer Diagnostic System ---")
    print("Please answer the following questions (press Enter to skip if not applicable).\n")

    # Define how to ask for each characteristic
    # Format: {attribute: (question_text, data_type)}
    questions = {
        "power_light": ("Is the power light 'on' or 'off'?", str),
        "beep_count": ("How many beeps do you hear? (Enter number)", int),
        "noise_type": ("Is there 'mechanical' clicking/grinding?", str),
        "performance": ("Is performance 'slow' or 'erratic'?", str),
        "shutdown": ("Does it shut down 'under_load'?", str),
        "case_temp": ("Is the case 'hot' to the touch?", str),
        "unknown_programs": ("Do you see unknown programs running? (y/n)", str),
    }

    for attr, (text, dtype) in questions.items():
        user_val = input(f"{text}: ").strip().lower()

        if user_val:
            # Handle Boolean conversions
            if dtype == int:
                try:
                    engine.declare(Symptom(**{attr: int(user_val)}))
                except ValueError: pass
            elif user_val in ['y', 'yes', 'true']:
                engine.declare(Symptom(**{attr: True}))
            elif user_val in ['n', 'no', 'false']:
                engine.declare(Symptom(**{attr: False}))
            else:
                engine.declare(Symptom(**{attr: user_val}))

    print("\n--- Running Diagnosis ---")
    engine.run()

if __name__ == "__main__":
    get_user_input()    