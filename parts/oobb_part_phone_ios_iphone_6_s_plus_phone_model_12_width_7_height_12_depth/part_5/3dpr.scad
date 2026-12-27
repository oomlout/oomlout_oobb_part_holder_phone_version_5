$fn = 50;

difference() {
	union() {
		translate(v = [-43.63, 46.485, -4.8]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [40.160000000000004, -53.5, 4.8]) {
							cube(size = [6.9399999999999995, 14.030000000000001, 2.4]);
						}
						translate(v = [38.660000000000004, -43.97, 4.8]) {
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
