# Clear the Board
clear()

# Import the Functions for each crop type
import x_functions

# parameters
n = get_world_size() # world size (n x n)
w = 0.5 # water

# Row of sunflowers
sunflowers = 0

# Drones on Each crop
grass = 32
bush = 0
tree = 0
carrot = 0
pumpkin = 0
cactus = 0

# Number of drones:
no_drones = max_drones()
print('Total Drones is:', no_drones)

# Ensure the number of columns is fine
total_rows = grass + bush + tree + carrot + pumpkin + cactus
if total_rows != total_rows:
	print('Incorrect Row Count')

# Drones needed per crop
dgrass = grass//(n//no_drones)
dbush = bush//(n//no_drones)
dtree = tree//(n//no_drones)
dcarrot = carrot//(n//no_drones)
dpumpkin = pumpkin//(n//no_drones)
dcactus = cactus//(n//no_drones) 

# List of Col for each crop
column_total = 0

# Grass
def run_grass():
	while True:
		x_functions.grass(n,i,j,w,s)

for _ in range(dgrass):
	grass_width = grass//dgrass
	i = column_total 
	j = column_total + grass_width 
	s = sunflowers
	spawn_drone(run_grass)
	column_total += grass_width 
	for _ in range(grass_width):
		move(East)

# Bush
def run_bush():
	while True:
		x_functions.bush(n,i,j,w,s)

for _ in range(dbush):
	bush_width = bush//dbush
	i = column_total 
	j = column_total + bush_width 
	s = sunflowers
	spawn_drone(run_bush)
	column_total += bush_width 
	for _ in range(bush_width):
		move(East)

# Tree
def run_tree():
	while True:
		x_functions.tree(n,i,j,w,s)

for _ in range(dtree):
	tree_width = tree//dtree
	i = column_total 
	j = column_total + tree_width 
	s = sunflowers
	spawn_drone(run_tree)
	column_total += tree_width 
	for _ in range(tree_width):
		move(East)

# Carrot
def run_carrot():
	while True:
		x_functions.carrot(n,i,j,w,s)

for _ in range(dcarrot):
	carrot_width = carrot//dcarrot
	i = column_total 
	j = column_total + carrot_width 
	s = sunflowers
	spawn_drone(run_carrot)
	column_total += carrot_width 
	for _ in range(carrot_width):
		move(East)

# Pumpkin
def run_pumpkin():
	while True:
		x_functions.pumpkin(n,i,j,w,s)

for _ in range(dpumpkin):
	pumpkin_width = pumpkin//dpumpkin
	i = column_total 
	j = column_total + pumpkin_width 
	s = sunflowers
	spawn_drone(run_pumpkin)
	column_total += pumpkin_width 
	for _ in range(pumpkin_width):
		move(East)

# Cactus
def run_cactus():
	while True:
		x_functions.cactus(n,i,j,w,s)

for _ in range(dcactus):
	cactus_width = cactus//dcactus
	i = column_total 
	j = column_total + cactus_width 
	s = sunflowers
	spawn_drone(run_cactus)
	column_total += cactus_width 
	for _ in range(cactus_width):
		move(East)

# Final Drone
while get_pos_x() < (n-1):
	move(East)
while get_pos_y() > 0:
	move(South)
	
run_grass()
