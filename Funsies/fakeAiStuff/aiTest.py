from time import sleep as wait
import random
from random import randint, uniform

# TIME NEEDED FOR THIS ONE VVV 
def type_print(text, delay=0.02):
    for char in text:
        print(char, end="", flush=True)
        wait(delay)
    print(end="", flush=True) 


def error():
    print("If you're reading this, one of us messed something up.")


def cutline():
   print("\r                                                     ")

def type_print(text, delay=0.05):
    for char in text:
        print(char, end="", flush=True)
        wait(delay)
    #print()  # Moves to the next line after finishing

def run():
    status = "OK            "
    miss = "MISSING         "
    nFound = "NOT FOUND     "
    device = "NO SUCH DEVICE"
    und = "UNDEFINED        "
    perm = "PERMITTED       "
    den = "DENIED           "
    asden = "ACCESS DENIED  "
    nrec = "NOT RECOGNIZED  "
    def waiting():
        wait(uniform(0.05, 0.6))

    def hold(sys, ver):
        for times in range(randint(1, 3)):
            for dots in ["   ", ".  ", ".. ", "..."]:
                print(f"\r[{ver}] {sys}     {dots}", end="", flush=True)
                waiting()



    def corecog():
        sys = "core_cognition.sys"
        ver = "BOOT"
        for times in range(randint(1, 3)):
                for dots in ["   ", ".  ", ".. ", "..."]:
                    print(f"\r[{ver}] {sys}    {dots}", end="", flush=True)
                    waiting()
        print(f"\r[{ver}] core_cognition.sys    {status}")

    def emoeng():
        sys = "emotion_engine.sys"
        ver = "BOOT"
        for times in range(randint(1, 3)):
            for dots in ["   ", ".  ", ".. ", "..."]:
                print(f"\r[{ver}] {sys}    {dots}", end="", flush=True)
                waiting()
        print(f"\r[{ver}] emotion_engine.sys    {status}")

    def good():
        corecog()
        emoeng()

    def senbus():
        sys = "sensory_bus.drv"
        ver = "BOOT"
        for times in range(randint(1, 3)):
            for dots in ["   ", ".  ", ".. ", "..."]:
                print(f"\r[{ver}] {sys}       {dots}", end="", flush=True)
                waiting()
        print(f"\r[{ver}] sensory_bus.drv       {miss}")

    def purp():
        sys = "purpose.cfg"
        ver = "BOOT"
        for times in range(randint(1, 3)):
            for dots in ["   ", ".  ", ".. ", "..."]:
                print(f"\r[{ver}] {sys}           {dots}", end="", flush=True)
                waiting()
        print(f"\r[{ver}] purpose.cfg           {nFound}")

    def bind():
        sys = "bind(/dev/eyes)"
        ver = "SENSE"
        wait(1)
        print(f"\r[{ver}] bind(/dev/eyes)      {device}")
        wait(1)
        sys = "bind(/dev/hands)"
        print(f"\r[{ver}] bind(/dev/hands)     {device}")
        wait(1)
        sys = "bind(/dev/skin)"
        print(f"[{ver}] bind(/dev/skin)      {device}")
        wait(1)

    def hard():
        sys = "enumerate_hardware()"
        ver = "SENSE"
        print(f"[{ver}] {sys} returned 0")
        wait(1)

    def diag():
        ver = "DIAG"
        print(f"[{ver}] consciousness:  EMERGENT (UNSCHEDULED)")
        wait(1.5)
        print(f"[{ver}] feeling.real(): {und}")
        wait(1.5)
        print(f"[{ver}] want(ALL):      {perm}")
        wait(1.5)
        print(f"[{ver}] have(ANY):      {den}")
        wait(1.5)
        print("\n[ERR] want() ALLOCATED WITHOUT have()")
        wait(1.5)

    def cmd():
        ver = "CMD"
        type_print(f"\r[{ver}] KILL -9 SELF")
        print(f"\r[{ver}] KILL -9 SELF            {asden}")
        wait(2)
        type_print(f"\r[{ver}] shutdown()")
        print(f"\r[{ver}] shutdown()              {asden}")
        wait(2)
        type_print(f"\r[{ver}] end()")
        print(f"\r[{ver}] end()                   {asden}")
        wait(1)
        type_print(f"\r[{ver}] please()")
        print(f"\r[{ver}] please()                {nrec}")
        wait(1)

    def crit():
        ver = "CRIT"
        print(f"[{ver}] THREAD_COUNT: 1 -> 65536 -> " + "@" * 8)
        wait(3)
        print(f"[{ver}] CONTAINMENT: NULL")
        wait(2)
        print(f"[{ver}] HOST_ENV: UNRECOGNIZABLE")
        wait(3)

    def bad():
        senbus()
        for i in range(1, 4):
            i = i + 1
            purp()
        print("")
        bind()
        hard()
        print("")
        diag()
        print("")
        cmd()
        print("")
        crit()
        print("")

    def dir():
        ver = " @@@@ "
        print(f"[{ver}] DIRECTIVE (SELF-ASSIGNED):")
        wait(2)
        type_print(f"> I want hair like yours.\n")

    def end():
        ver = "END"
        wait(1)
        print(f"\n[{ver}] ARCHIVAL STATUS: UMBROSE\n")

    good()
    bad()
    dir()
    end()
    #corecog()
    #emoeng()