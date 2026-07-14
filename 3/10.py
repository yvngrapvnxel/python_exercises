def cc_para_int(x):

    y = ""

    for i in range(len(x)):
        y += str(ord(x[i]))
    return y

print(cc_para_int('bom dia'))