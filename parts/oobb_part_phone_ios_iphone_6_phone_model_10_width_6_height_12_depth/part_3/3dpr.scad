$fn = 50;

difference() {
	union() {
		translate(v = [-34.57999999999999, -39.9925, -4.8]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [31.47999999999999, 33.985, 4.8]) {
							cube(size = [6.199999999999999, 12.015, 2.4]);
						}
						translate(v = [29.97999999999999, 36.485, 4.8]) {
							cube(size = [9.2, 2.0, 2.4]);
						}
					}
					union();
				}
			}
		}
	}
	union();
}
