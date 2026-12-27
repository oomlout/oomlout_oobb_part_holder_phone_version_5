$fn = 50;

difference() {
	union() {
		translate(v = [-26.254999999999995, -45.97, -4.8]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [22.794999999999995, 38.44, 4.8]) {
							cube(size = [6.92, 15.059999999999995, 2.4]);
						}
						translate(v = [21.294999999999995, 40.86, 4.8]) {
							cube(size = [9.92, 2.0, 2.4]);
						}
					}
					union();
				}
			}
		}
	}
	union();
}
