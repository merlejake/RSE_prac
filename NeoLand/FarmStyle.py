def HayPattern():
	ground_type = get_ground_type()
	if ground_type != Grounds.Grassland:
		till()
	if can_harvest():
		harvest()
