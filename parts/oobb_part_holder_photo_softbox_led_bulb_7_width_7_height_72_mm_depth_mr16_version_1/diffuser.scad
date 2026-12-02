$fn = 96;

difference() {
	union() {
		translate(v = [0, 0, 0]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						hull() {
							translate(v = [-45.0, 45.0, 0]) {
								cylinder(h = 0.5, r = 7);
							}
							translate(v = [45.0, 45.0, 0]) {
								cylinder(h = 0.5, r = 7);
							}
							translate(v = [-45.0, -45.0, 0]) {
								cylinder(h = 0.5, r = 7);
							}
							translate(v = [45.0, -45.0, 0]) {
								cylinder(h = 0.5, r = 7);
							}
						}
					}
					union() {
						translate(v = [-45.0, -45.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [-45.0, -30.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [-45.0, -15.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [-45.0, 0.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [-45.0, 15.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [-45.0, 30.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [-45.0, 45.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [-30.0, -45.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [-30.0, 45.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [-15.0, -45.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [-15.0, 45.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [0.0, -45.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [0.0, 45.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [15.0, -45.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [15.0, 45.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [30.0, -45.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [30.0, 45.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [45.0, -45.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [45.0, -30.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [45.0, -15.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [45.0, 0.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [45.0, 15.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [45.0, 30.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [45.0, 45.0, -100.0]) {
							cylinder(h = 200, r = 3.25);
						}
						translate(v = [-45.0, -45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-45.0, -37.5, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-45.0, -30.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-45.0, -22.5, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-45.0, -15.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-45.0, -7.5, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-45.0, 0.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-45.0, 7.5, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-45.0, 15.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-45.0, 22.5, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-45.0, 30.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-45.0, 37.5, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-45.0, 45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-37.5, -45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-37.5, 45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-30.0, -45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-30.0, 45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-22.5, -45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-22.5, 45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-15.0, -45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-15.0, 45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-7.5, -45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [-7.5, 45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [0.0, -45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [0.0, 45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [7.5, -45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [7.5, 45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [15.0, -45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [15.0, 45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [22.5, -45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [22.5, 45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [30.0, -45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [30.0, 45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [37.5, -45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [37.5, 45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [45.0, -45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [45.0, -37.5, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [45.0, -30.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [45.0, -22.5, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [45.0, -15.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [45.0, -7.5, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [45.0, 0.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [45.0, 7.5, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [45.0, 15.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [45.0, 22.5, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [45.0, 30.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [45.0, 37.5, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
						translate(v = [45.0, 45.0, -100.0]) {
							cylinder(h = 200, r = 1.8);
						}
					}
				}
			}
		}
	}
	union();
}
