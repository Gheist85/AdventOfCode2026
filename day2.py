puzzleinput = """yygoyovgyovyorrrorvovyvrogvrroorrvvvoorgrorrrgyrryovyyovrygrooyvoroovyroyoovyvoovvrroyvrvyggrroyvyorvoyrvgrrvvrorroryrvorvovyyrgyorryovyvvryggyovvyvovvrvovovrgvrvgovoyrrrrrvovrgvyyogogorvvgrrvoyoyrvryyvyrroyvgvrvvvvrororrrryyrvvovyooooroygvrvrorvrvrvoogrryggovogvygrvvrgvoorvgyyyrgryvvovrgvoorrvgrgyvyvvovoroororvgorrgvgyorgovvovrovorvroovrgvyovorogvovrrovorvyoooorogoygvvvvvgvyrogovgyovgrrrgyvrrgovrrorogrrorvyrvoyovorvygroyrorrgyyyrogryvyvvrovgvorvggvoovgroooyrrvyggygoryroyvorrvyovorrovyvovogyvrrvyoorgovoyggygvgrrgrvrrorvrggyvovoyvyyryoyoovyryrvyorgrrrvvrvrvvoyyvrvvgoyvvoovrvvvvgvyvyovgvrooyoogvgoogvyoorvrvrgvrvorogovvvrogvvoyggvygroooyrrrgyrrooryoovrvoyggrygyoorgyyrvrrrvvogoroyovorgryrroorrooogvrogyyryrorrgrrvogoyooroogyroorvryrggoovorrvygvvrgogooryrvvrvrgggyovrggyooovrgoggrvoyooggrvoorvygyrryvrgoryooorvgrgogovgrvyyooogrorgoyoyyyryryvvyyvrrrogvygrrrvvrgvoorgrrrygvvroroovovryrgoryrgrrvoyvgvgvorovorvvyvgrryrrryoyvyoorrorogyovyovrrrgryvrrrroorvogvvvyvggovyyvro"""
testinput = """obbvb"""
testinput2 = """roygbv"""
testinput3 = """vvvvvv"""
def main():
    print(f"part1: {traveler(puzzleinput)}")
    print(f"part1: {traveler(maximiser(puzzleinput))}")


def traveler(puzzlegoeshere):
    waypoints = "roygbv"
    distance = 0
    position = 0
    for x in puzzlegoeshere:
        newposition = waypoints.index(x)
        traveled = 0
        temp = waypoints.index(x) - position
        match temp:
            case 0:
                traveled = 6
            case -1:
                traveled = 5
            case -2:
                traveled = 4
            case -3:
                traveled = 3
            case -4:
                traveled = 2
            case -5:
                traveled = 1
            case _:
                traveled = temp
        position = newposition
        distance = distance + traveled

    return distance 

def maximiser(puzzlegoeshere):
    sortorder = {'r':  0, 'v':  1, 'b': 2, 'g': 3, 'y': 4, 'o': 5,}
    return sorted(puzzlegoeshere,key=sortorder.get)
    
        
        

main()