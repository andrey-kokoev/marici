"""Can each endpoint return by deletion through either recorded source?"""
from check_square_source_growth import run, spoke_layer, complementing_turn
from ramsey_forward_constructor import initial_pair, two_arm_step, shared_square


def induced_map(source, host):
    n = len(host)
    def visit(domains, used):
        if not domains:
            return used
        i = min(domains, key=lambda k: domains[k].bit_count())
        choices = domains[i]
        while choices:
            bit = choices & -choices
            choices -= bit
            v = bit.bit_length()-1
            rest = {k: d & ~bit & (host[v] if k in source[i] else ~host[v])
                    for k,d in domains.items() if k != i}
            if all(rest.values()):
                match = visit(rest, {**used, i:v})
                if match is not None:
                    return match
        return None
    return visit(dict.fromkeys(range(len(source)), (1 << n)-1), {})


if __name__ == '__main__':
    p,_ = two_arm_step(initial_pair())
    g,c,u = shared_square(p,(0,1))
    sources = {(3,5):spoke_layer(g,c,u), (4,4):complementing_turn(g,c,u)[0]}
    for forward in sources:
        _,m,_ = run(p,(0,1),forward)
        host = [sum(1<<j for j in range(24) if i!=j and m[tuple(sorted((i,j)))]) for i in range(24)]
        for back,source in sources.items():
            exists = induced_map(source,host) is not None
            print(forward,back,exists)
            assert exists == (forward == back)
