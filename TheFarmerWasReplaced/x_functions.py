# Starting Sunflower Rows
def sunflower(w, s):
	for _ in range(s):
		if can_harvest():
			harvest()
		if get_ground_type() != Grounds.Soil:
			till()
		plant(Entities.Sunflower)
		if get_water() < w:
			use_item(Items.Water)
		move(North)

# Grass Column
def grass(n, i, j, w, s):
	for _ in range(j - i):
		sunflower(w, s)
		for _ in range(s, n):
			if can_harvest():
				harvest()
			if get_ground_type() == Grounds.Soil:
				till()
			if get_water() < w:
				use_item(Items.Water)
			# use_item(Items.Fertilizer)
			move(North)
# Bush Column
def bush(n, i, j, w, s):
	for _ in range(j - i):
		sunflower(w, s)
		for _ in range(s, n):
			if can_harvest():
				harvest()
			if get_ground_type() == Grounds.Soil:
				till()
			plant(Entities.Bush)
			if get_water() < w:
				use_item(Items.Water)
			move(North)

# Tree Column
def tree(n, i, j, w, s):
	for even in range(j - i):
		sunflower(w, s)
		if i % 2 == 0:
			for k in range(s, n):
				if can_harvest():
					harvest()
				if k % 2 == 0:
					plant(Entities.Tree)
				if get_water() < w:
					use_item(Items.Water)
				move(North)
		else:
			for k in range(s, n):
				if can_harvest():
					harvest()
				if (k + 1) % 2 == 0:
					plant(Entities.Tree)
				if get_water() < w:
					use_item(Items.Water)
				move(North)

# Carrot Column
def carrot(n, i, j, w, s):
	for _ in range(j - i):
		sunflower(w, s)
		for _ in range(s, n):
			if can_harvest():
				harvest()
			if get_ground_type() != Grounds.Soil:
				till()
			plant(Entities.Carrot)
			if get_water() < w:
				use_item(Items.Water)
			move(North)

# Pumpkin Column
def pumpkin(n, i, j, w, s):
	for _ in range(j - i):
		sunflower(w, s)
		for _ in range(s, n):
			if can_harvest():
				harvest()
			if get_ground_type() != Grounds.Soil:
				till()
			plant(Entities.Pumpkin)
			if get_water() < w:
				use_item(Items.Water)
			move(North)

# Cactus Column
def cactus(n, i, j, w, s):
	for _ in range(j - i):
		sunflower(w, s)
		for _ in range(s, n):
			if can_harvest():
				harvest()
			if get_ground_type() != Grounds.Soil:
				till()
			plant(Entities.Cactus)
			if get_water() < w:
				use_item(Items.Water)
			move(North)
