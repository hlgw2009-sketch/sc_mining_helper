#code to check what ore the signiture
mining_sigs_dict = {3000:'FPS Mineable',3170:'Quantainium',3185:'Stileron',3200:'Savrilium',3370:'Ouratite',3385:'Riccite',3400:'Lindinium',3540:'Beryl',3555:'Taranite',3570:'Borase',3585:'Gold',3600:'Bexalite',3825:'Laranite',3840:'Aslarite',3855:'Titanium',3870:'Tungsten',3885:'Agricium',3900:'Torite',4000:'Ground Vehicle Mineable',4180:'Hephestanite',4195:'Tin',4210:'Quartz',4225:'Corundum',4240:'Copper',4255:'Silicon',4270:'Iron',4285:'Aluminium',4300:'Ice'}
def check_signature(signature):
    if var_check(signature):
        return("Please enter a valid signature.")
    else:
        signature = int(signature)
        for sig in reversed(mining_sigs_dict):
            if signature % sig == 0:
                quantity = signature // sig
                return(f"The rock is {mining_sigs_dict[sig]} with {quantity} rocks.")
        return('Not an ore signature.')

def var_check(signature):
    if signature.isnumeric():
        return False
    else:
        return True