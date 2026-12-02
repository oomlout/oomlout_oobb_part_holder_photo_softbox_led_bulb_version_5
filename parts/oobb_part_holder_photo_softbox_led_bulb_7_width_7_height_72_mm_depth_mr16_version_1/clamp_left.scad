$fn = 96;

difference() {
	union() {
		translate(v = [10.1, 0, 30.199999999999996]) {
			rotate(a = [0, -90, 0]) {
				difference() {
					union() {
						translate(v = [0, 0, 0]) {
							rotate(a = [0, 0, 45]) {
								difference() {
									union() {
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, 0]) {
												hull() {
													difference() {
														union() {
															translate(v = [-23.002, -22.249289005158783, 0]) {
																cube(size = [0.05, 3.4, 7.4]);
															}
															translate(v = [-14.526, -31.074210959321192, 0]) {
																cube(size = [0.05, 5.6, 13.8]);
															}
														}
														union();
													}
												}
											}
										}
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, 0]) {
												hull() {
													difference() {
														union() {
															translate(v = [-14.526, -31.074210959321192, 0]) {
																cube(size = [0.05, 5.6, 13.8]);
															}
															translate(v = [-6.05, -36.384534130192606, 0]) {
																cube(size = [0.05, 8, 20.2]);
															}
														}
														union();
													}
												}
											}
										}
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, 0]) {
												hull() {
													difference() {
														union() {
															translate(v = [-6.05, -36.384534130192606, 0]) {
																cube(size = [0.05, 8, 20.2]);
															}
															translate(v = [-3.05, -36.384534130192606, 0]) {
																cube(size = [0.05, 8, 20.2]);
															}
														}
														union();
													}
												}
											}
										}
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, 0]) {
												hull() {
													difference() {
														union() {
															translate(v = [-23.002, 18.849289005158784, 0]) {
																cube(size = [0.05, 3.4, 7.4]);
															}
															translate(v = [-14.526, 25.47421095932119, 0]) {
																cube(size = [0.05, 5.6, 13.8]);
															}
														}
														union();
													}
												}
											}
										}
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, 0]) {
												hull() {
													difference() {
														union() {
															translate(v = [-14.526, 25.47421095932119, 0]) {
																cube(size = [0.05, 5.6, 13.8]);
															}
															translate(v = [-6.05, 28.384534130192606, 0]) {
																cube(size = [0.05, 8, 20.2]);
															}
														}
														union();
													}
												}
											}
										}
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, 0]) {
												hull() {
													difference() {
														union() {
															translate(v = [-6.05, 28.384534130192606, 0]) {
																cube(size = [0.05, 8, 20.2]);
															}
															translate(v = [-3.05, 28.384534130192606, 0]) {
																cube(size = [0.05, 8, 20.2]);
															}
														}
														union();
													}
												}
											}
										}
										cylinder(h = 7.4, r = 32.3);
									}
									union() {
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, -45]) {
												difference() {
													union() {
														translate(v = [-167.5690682603852, -137.3690682603852, -0.05]) {
															cube(size = [137.3690682603852, 274.7381365207704, 20.3]);
														}
													}
													union();
												}
											}
										}
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, 0]) {
												hull() {
													difference() {
														union() {
															translate(v = [0, 0, 13.849494936611665]) {
																cylinder(h = 0.05, r = 28.15);
															}
															translate(v = [0, 0, 68.5]) {
																hull() {
																	translate(v = [-34.0, 34.0, 0]) {
																		cylinder(h = 0.05, r = 5.65);
																	}
																	translate(v = [34.0, 34.0, 0]) {
																		cylinder(h = 0.05, r = 5.65);
																	}
																	translate(v = [-34.0, -34.0, 0]) {
																		cylinder(h = 0.05, r = 5.65);
																	}
																	translate(v = [34.0, -34.0, 0]) {
																		cylinder(h = 0.05, r = 5.65);
																	}
																}
															}
														}
														union();
													}
												}
											}
										}
										translate(v = [-32.349999999999994, -32.384534130192606, 16.2]) {
											rotate(a = [0, 90, 0]) {
												cylinder(h = 26.349999999999998, r = 4.5);
											}
										}
										translate(v = [-32.3, -32.384534130192606, 16.2]) {
											rotate(a = [0, 90, 0]) {
												cylinder(h = 32.349999999999994, r = 1.7);
											}
										}
										translate(v = [-32.349999999999994, 32.384534130192606, 16.2]) {
											rotate(a = [0, 90, 0]) {
												cylinder(h = 26.349999999999998, r = 4.5);
											}
										}
										translate(v = [-32.3, 32.384534130192606, 16.2]) {
											rotate(a = [0, 90, 0]) {
												cylinder(h = 32.349999999999994, r = 1.7);
											}
										}
										translate(v = [0, 0, -0.05]) {
											cylinder(h = 7.5, r = 23.5);
										}
										translate(v = [0, 0, 3]) {
											cylinder(h = 2.2, r = 25.5);
										}
										translate(v = [0, 0, -6.899494936611665]) {
											sphere(r = 25.5);
										}
										translate(v = [-0.15, -137.3690682603852, -0.05]) {
											cube(size = [137.3690682603852, 274.7381365207704, 20.3]);
										}
										translate(v = [0, 0, 7.45]) {
											cylinder(h = 6.449494936611665, r = 28.15);
										}
									}
								}
							}
						}
					}
					union();
				}
			}
		}
	}
	union();
}
