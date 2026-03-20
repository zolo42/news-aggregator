import gamespotru
import gazetaru
import igromaniaru
import lentaru
import smi2


def get_all_api():
    all_api = [gazetaru.gazetaru(), igromaniaru.igromania(), lentaru.lenta(), smi2.smi2ru()]
    return all_api
