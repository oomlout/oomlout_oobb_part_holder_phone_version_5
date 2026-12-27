$fn = 50;

difference() {
	union() {
		translate(v = [-32.80500000000001, 45.97, -4.8]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [28.805, -53.5, 4.8]) {
							cube(size = [8.0, 15.059999999999995, 2.4]);
						}
						translate(v = [27.305, -42.86, 4.8]) {
							cube(size = [11.0, 2.0, 2.4]);
						}
					}
					union();
				}
			}
		}
	}
	union();
}
