import MapTraversal
import FarmStyle
world_size = get_world_size()
current_plant = "tree"
while True:
	MapTraversal.HayMovement(world_size)
	FarmStyle.GrowthPattern(current_plant)

