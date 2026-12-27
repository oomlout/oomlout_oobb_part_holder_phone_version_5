$fn = 50;

difference() {
	union() {
		translate(v = [-34.504999999999995, -40.03, -4.8]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [31.034999999999997, 34.06, 4.8]) {
							cube(size = [6.9399999999999995, 11.939999999999998, 2.4]);
						}
						translate(v = [29.534999999999997, 36.56, 4.8]) {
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
