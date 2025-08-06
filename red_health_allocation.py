import json

num_hospitals = int(input("Enter number of hospitals: "))
global_kitty = float(input("Enter total discount kitty amount (₹): "))


hospital_weights = {
    "performanceScore": 0.3,
    "revenue": 0.3,
    "customerRating": 0.2,
    "serviceStandard": 0.2
}

agent_weights = {
    "performanceScore": 0.2,
    "seniorityMonths": 0.1,
    "targetAchievedPercent": 0.15,
    "activeClients": 0.1,
    "customerRetentionRate": 0.1,
    "newClientAcquisition": 0.1,
    "clientSatisfactionScore": 0.1,
    "upsellingCrossSellingRate": 0.1,
    "workloadComplexity": 0.05
}


min_hospital_discount = float(input("Enter minimum discount per hospital (₹): "))
max_hospital_discount = float(input("Enter maximum discount per hospital (₹): "))

min_agent_discount = float(input("Enter minimum discount per agent (₹): "))
max_agent_discount = float(input("Enter maximum discount per agent (₹): "))


def normalize(val, max_val):
    return val / max_val if max_val != 0 else 0

def compute_score(data, weights):
    return sum(data[k] * weights[k] for k in weights)

def justify(agent):
    r = agent["raw"]
    return f"Agent {agent['id']} has performance ({r['performanceScore']}), retention ({r['customerRetentionRate']}%), satisfaction ({r['clientSatisfactionScore']}), upselling rate ({r['upsellingCrossSellingRate']}%), {r['seniorityMonths']} months of experience, workload complexity ({r['workloadComplexity']})."

def collect_agent_input(agent_id):
    print(f"\nEnter details for Agent {agent_id}:")
    performanceScore = float(input("  Performance Score (0–100): "))
    seniorityMonths = float(input("  Seniority in Months: "))
    targetAchievedPercent = float(input("  Target Achieved (%): "))
    activeClients = float(input("  Active Clients: "))
    customerRetentionRate = float(input("  Customer Retention Rate (%): "))
    newClientAcquisition = float(input("  New Clients Acquired: "))
    clientSatisfactionScore = float(input("  Client Satisfaction (0–100): "))
    upsellingCrossSellingRate = float(input("  Upselling/Cross-selling Rate (%): "))
    workloadComplexity = float(input("  Workload Complexity (1–5): "))

    agent = {
        "id": str(agent_id),
        "performanceScore": normalize(performanceScore, 100),
        "seniorityMonths": normalize(seniorityMonths, 60),
        "targetAchievedPercent": normalize(targetAchievedPercent, 100),
        "activeClients": normalize(activeClients, 100),
        "customerRetentionRate": normalize(customerRetentionRate, 100),
        "newClientAcquisition": normalize(newClientAcquisition, 50),
        "clientSatisfactionScore": normalize(clientSatisfactionScore, 100),
        "upsellingCrossSellingRate": normalize(upsellingCrossSellingRate, 100),
        "workloadComplexity": normalize(workloadComplexity, 5),
        "raw": {
            "performanceScore": performanceScore,
            "seniorityMonths": seniorityMonths,
            "targetAchievedPercent": targetAchievedPercent,
            "activeClients": activeClients,
            "customerRetentionRate": customerRetentionRate,
            "newClientAcquisition": newClientAcquisition,
            "clientSatisfactionScore": clientSatisfactionScore,
            "upsellingCrossSellingRate": upsellingCrossSellingRate,
            "workloadComplexity": workloadComplexity
        }
    }

    return agent

def collect_hospital_input(hospital_id):
    print(f"\nEnter details for Hospital {hospital_id}:")
    performanceScore = float(input("  Performance Score (0–100): "))
    revenue = float(input("  Revenue in Lakhs: "))
    customerRating = float(input("  Customer Rating (0–5): "))
    serviceStandard = float(input("  Service Standard (0–5): "))

    hospital = {
        "id": f"H{hospital_id}",
        "performanceScore": normalize(performanceScore, 100),
        "revenue": normalize(revenue, 1000),
        "customerRating": normalize(customerRating, 5),
        "serviceStandard": normalize(serviceStandard, 5),
        "raw": {
            "performanceScore": performanceScore,
            "revenue": revenue,
            "customerRating": customerRating,
            "serviceStandard": serviceStandard
        },
        "agents": []
    }

    return hospital

def main():
    print(f"\n💰 Total Kitty Available: ₹{global_kitty}")

    
    hospitals = []
    hospital_scores = []

    # Step 1: Collect hospital data
    for i in range(1, num_hospitals + 1):
        hospital = collect_hospital_input(i)
        hospitals.append(hospital)
        hospital_scores.append(compute_score(hospital, hospital_weights))

    total_hospital_score = sum(hospital_scores)

    # Step 2: Allocate kitty to hospitals
    for i, hospital in enumerate(hospitals):
        share = hospital_scores[i] / total_hospital_score if total_hospital_score else 0
        raw_discount = share * global_kitty
        hospital_kitty = max(min_hospital_discount, min(max_hospital_discount, round(raw_discount, 2)))
        hospital["allocated_kitty"] = hospital_kitty

        print(f"\n🏥 Hospital {hospital['id']} allocated ₹{hospital_kitty} based on performance.")

        # Step 3: Collect agent data per hospital
        num_agents = int(input(f"  Enter number of agents in Hospital {hospital['id']}: "))
        for j in range(1, num_agents + 1):
            agent = collect_agent_input(f"{hospital['id']}_A{j}")
            hospital["agents"].append(agent)

    # Step 4: Allocate hospital kitty to agents
    final_allocations = []
    for hospital in hospitals:
        agents = hospital["agents"]
        if not agents:
            continue

        agent_scores = [compute_score(agent, agent_weights) for agent in agents]
        total_agent_score = sum(agent_scores)

        for agent, score in zip(agents, agent_scores):
            share = score / total_agent_score if total_agent_score else 0
            raw_discount = share * hospital["allocated_kitty"]
            assigned = max(min_agent_discount, min(max_agent_discount, round(raw_discount, 2)))

            alloc = {
                "id": agent["id"],
                "assignedDiscount": assigned,
                "hospitalId": hospital["id"],
                "justification": justify(agent)
            }

            final_allocations.append(alloc)

            print(f"\nAgent {alloc['id']} (Hospital {alloc['hospitalId']}) → ₹{alloc['assignedDiscount']}")
            print(f"Justification: {alloc['justification']}")

    # Step 5: Final JSON + Summary
    output = {
        "summary": f"Total kitty ₹{global_kitty} distributed to hospitals and their agents.",
        "allocations": final_allocations
    }

    print("\n\nJSON OUTPUT:")
    print(json.dumps(output, indent=2))

    print("\nSUMMARY:\n")
    print(f"Total kitty ₹{global_kitty} distributed to hospitals and their agents:\n")
    for alloc in final_allocations:
        print(f"Agent {alloc['id']} → ₹{alloc['assignedDiscount']}")
        print(f"Justification: {alloc['justification']}\n")

if __name__ == "__main__":
    main()                           