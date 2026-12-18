
value = "cinq"

def func(data):
    v = int(data)
    return v


try:
    result = func(value)

except IndexError:
    print('je gère autrement')
except (ValueError, LookupError):
    print('in except')
    result = 42


print('done', result)