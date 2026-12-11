def GrowthPattern(current_plant):
	if current_plant == "hay":
		HayPattern()
	elif current_plant == "tree":
		TreePattern()
	elif current_plant == "carrot":
		CarrotPattern()

def HayPattern():
	ground_type = get_ground_type()
	if ground_type != Grounds.Grassland:
		till()
	if can_harvest():
		harvest()

def CarrotPattern():
	ground_type = get_ground_type()
	if ground_type != Grounds.Soil:
		till()
	if can_harvest():
		harvest()
	plant(Entities.Carrot)

def TreePattern():
	if can_harvest():
		harvest()
	if (get_pos_x() + get_pos_y())%2 ==0:
		plant(Entities.Tree)
	else:
		plant(Entities.Bush)

