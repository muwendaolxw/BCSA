"""Minimal two-target allocation. No project imports, prior labels or learned risk term."""
def allocate(batch, budget, joint=True):
    if not isinstance(budget,int) or budget<0:
        raise ValueError('nonnegative integer budget required')
    paths={0:(0.,[])}
    for pair in batch.values():
        a,b=pair
        p,q=a['p'],b['p']
        da,db=a['u']-p,b['u']-q
        # The sole difference between the two objectives is da*db on action 3.
        gains=(0.,da*q,db*p,da*q+db*p+(da*db if joint else 0.))
        best={}
        for mask,gain in enumerate(gains):
            if (mask&1 and not a['use']) or (mask&2 and not b['use']):continue
            for used,(value,path) in paths.items():
                cost=used+mask.bit_count()
                if cost<=budget and (cost not in best or value+gain>best[cost][0]):
                    best[cost]=(value+gain,path+[mask])
        paths=best
    cost=max(paths,key=lambda c:(paths[c][0],-c))
    return dict(zip(batch,paths[cost][1]))
