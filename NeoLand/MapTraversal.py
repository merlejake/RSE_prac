#Grid traversal
def MovementGrid(target_x, target_y):
	pos_x = get_pos_x()
	pos_y = get_pos_y()

	#updated pos
	new_pos_x = pos_x - target_x
	new_pos_y = pos_y - target_y



	MovmentHelper(new_pos_x,West,East)
	MovmentHelper(new_pos_y,South,North)

def MovmentHelper(distance,pos_dir,neg_dir):
	if distance < 0:
		for i in range(distance*-1):
			move(neg_dir)
	else:
		for i in range(distance):
			move(pos_dir)

def HayMovement(world_size):
	buffer = world_size -1
	pos_x = get_pos_x()
	pos_y = get_pos_y()

	if pos_x == buffer:
		MovementGrid(0,pos_y+1)
	else: 
		MovementGrid(pos_x+1,pos_y)