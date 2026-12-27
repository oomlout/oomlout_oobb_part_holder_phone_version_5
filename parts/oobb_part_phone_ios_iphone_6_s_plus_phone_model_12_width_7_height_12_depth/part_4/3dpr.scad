$fn = 50;

difference() {
	union() {
		translate(v = [-30.950000000000003, -46.485, -4.8]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [27.480000000000004, 39.47, 4.8]) {
							cube(size = [6.9399999999999995, 14.030000000000001, 2.4]);
						}
						translate(v = [25.980000000000004, 41.97, 4.8]) {
							cube(size = [9.94, 2.0, 2.4]);
						}
					}
					union();
				}
			}
		}
	}
	union();
}
