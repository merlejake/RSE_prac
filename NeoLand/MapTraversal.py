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
		for i in range(distance):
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



#Now look at the structure of your two if/else blocks (one for x, one for y). 
#They repeat the exact same pattern: compute a signed distance, pick a positive or negative direction, take abs(distance) steps.

#How could you extract that repeated axis-stepping logic into a single helper function—say, step_axis(distance, pos_dir, neg_dir)—so
# MovementGrid doesn't duplicate the loop and sign check twice?