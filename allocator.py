import numpy as np

def normalize(value, min_val, max_val):
    return (value - min_val) / (max_val - min_val) if max_val > min_val else 0.0

def allocate_discounts(input_data, config_data):
    agents = input_data['agents']
    kitty = input_data['siteKitty']
    weights = config_data['weights']
    min_discount = config_data['minPerAgent']
    max_discount = config_data['maxPerAgent']

    # Extract all parameter keys
    param_keys = list(weights.keys())

    # Gather stats for normalization
    stats = {key: [agent.get(key, 0) for agent in agents] for key in param_keys}
    min_vals = {key: min(vals) for key, vals in stats.items()}
    max_vals = {key: max(vals) for key, vals in stats.items()}

    scores = []
    for agent in agents:
        score = 0
        for key in param_keys:
            val = agent.get(key, 0)
            norm_val = normalize(val, min_vals[key], max_vals[key])
            score += norm_val * weights[key]
        scores.append(score)

    total_score = sum(scores)
    allocations = []

    for agent, score in zip(agents, scores):
        proportion = score / total_score if total_score > 0 else 1 / len(agents)
        raw_discount = round(proportion * kitty, 2)
        assigned = max(min_discount, min(max_discount, raw_discount))

        justification = (
            f"Agent {agent['id']} has performance ({agent.get('performanceScore', 'N/A')}), "
            f"client retention ({agent.get('customerRetentionRate', 'N/A')}%), "
            f"satisfaction ({agent.get('clientSatisfactionScore', 'N/A')}), "
            f"upselling rate ({agent.get('upsellingCrossSellingRate', 'N/A')}%), "
            f"{agent.get('seniorityMonths', 'N/A')} months of experience, "
            f"workload complexity ({agent.get('workloadComplexity', 'N/A')})."
        )

        allocations.append({
            'id': agent['id'],
            'assignedDiscount': round(assigned, 2),
            'justification': justification
        })

    return {'allocations': allocations}
