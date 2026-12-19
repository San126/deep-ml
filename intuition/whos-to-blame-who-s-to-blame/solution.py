def effect(paths):
    # paths: every route from the input to the output,
    #        each a list of its stages' rates, in order
    # return how much the output moves per 1 unit of nudge at the input
 
    rates = 0;
    for x in paths:
        input = 1; 
        for stage in x:
            input *= stage
        rates += input
    return rates
    pass
