$fn = 50;

difference() {
	union() {
		translate(v = [-39.364999999999995, -45.97, -4.8]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [35.904999999999994, 38.44, 4.8]) {
							cube(size = [6.92, 15.059999999999995, 2.4]);
						}
						translate(v = [34.404999999999994, 40.86, 4.8]) {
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
