$fn = 96;

difference() {
	union() {
		translate(v = [5.9, 0, 31.35]) {
			rotate(a = [0, -90, 0]) {
				difference() {
					union() {
						cylinder(h = 11.8, r = 32.35);
						translate(v = [-6, -38.35, 0]) {
							cube(size = [6, 9.0, 11.8]);
						}
						translate(v = [-6, 29.35, 0]) {
							cube(size = [6, 9.0, 11.8]);
						}
					}
					union() {
						translate(v = [0, 0, -0.05]) {
							cylinder(h = 11.9, r = 23.5);
						}
						translate(v = [0, 0, 3]) {
							cylinder(h = 2.2, r = 25.5);
						}
						translate(v = [0, 0, -6.899494936611665]) {
							sphere(r = 25.5);
						}
						translate(v = [0, 0, 6.800000000000001]) {
							cylinder(h = 2.8, r = 29.95);
						}
						translate(v = [0, 0, 6.800000000000001]) {
							cylinder(h = 5.05, r = 28.15);
						}
						translate(v = [-32.4, -33.85, 5.9]) {
							rotate(a = [0, 90, 0]) {
								cylinder(h = 32.45, r = 1.7);
							}
						}
						translate(v = [-32.4, 33.85, 5.9]) {
							rotate(a = [0, 90, 0]) {
								cylinder(h = 32.45, r = 1.7);
							}
						}
						translate(v = [-32.4, -33.85, 5.9]) {
							rotate(a = [0, 90, 0]) {
								cylinder(h = 26.400000000000002, r = 3.25);
							}
						}
						translate(v = [-32.4, 33.85, 5.9]) {
							rotate(a = [0, 90, 0]) {
								linear_extrude(height = 26.400000000000002) {
									polygon(points = [[3.3486315612998294, 0.0], [1.6743157806499152, 2.9], [-1.674315780649914, 2.9000000000000004], [-3.3486315612998294, 4.10089092306964e-16], [-1.6743157806499163, -2.8999999999999995], [1.6743157806499152, -2.9]]);
								}
							}
						}
						translate(v = [-0.15, -141.4, -0.05]) {
							cube(size = [141.4, 282.8, 11.9]);
						}
						translate(v = [-172.75, -141.4, -0.05]) {
							cube(size = [141.4, 282.8, 11.9]);
						}
					}
				}
			}
		}
	}
	union();
}
