from parser import gamespotru
from parser import gazetaru
from parser import igromaniaru
from parser import lentaru
from parser import smi2


def get_all_api():
    all_api = gazetaru.gazetaru()
    # all_api.update(igromaniaru.igromania())
    # all_api.update(lentaru.lenta())
    # all_api.update(smi2.smi2ru())
    return all_api
