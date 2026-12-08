#Grid traversal
def MovementGrid(x_change, y_change):
	pos_x = get_pos_x()
	pos_y = get_pos_y()

	#updated pos
	new_pos_x = pos_x - x_change
	new_pos_y = pos_y - y_change

	if new_pos_x < 0:
		new_pos_x = new_pos_x * -1
		for i in range(new_pos_x):
			move(East)
	else:
		for i in range(new_pos_x):
			move(West)

	if new_pos_y < 0:
		new_pos_y = new_pos_y * -1
		for i in range(new_pos_y):
			move(North)
	else:
		for i in range(new_pos_y):
			move(South)

def HayMovement(world_size):
	buffer = world_size -1
	pos_x = get_pos_x()
	pos_y = get_pos_y()

	if pos_x == buffer:
		MovementGrid(0,pos_y+1)
	else: 
		MovementGrid(pos_x+1,pos_y)