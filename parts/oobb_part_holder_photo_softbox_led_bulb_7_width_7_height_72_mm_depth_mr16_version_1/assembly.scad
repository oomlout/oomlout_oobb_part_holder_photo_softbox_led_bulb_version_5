$fn = 96;

difference() {
	union() {
		translate(v = [0, 0, 0.5]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [0, 0, 71.5]) {
							rotate(a = [180, 0, 0]) {
								difference() {
									union() {
										translate(v = [0, 0, 68.5]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														hull() {
															translate(v = [-45.0, 45.0, 0]) {
																cylinder(h = 3, r = 7);
															}
															translate(v = [45.0, 45.0, 0]) {
																cylinder(h = 3, r = 7);
															}
															translate(v = [-45.0, -45.0, 0]) {
																cylinder(h = 3, r = 7);
															}
															translate(v = [45.0, -45.0, 0]) {
																cylinder(h = 3, r = 7);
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
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, 0]) {
												hull() {
													difference() {
														union() {
															translate(v = [-6, -35.9, 12.200000000000001]) {
																cube(size = [12, 10.4, 0.05]);
															}
															translate(v = [-6, -35.9, 13.849494936611665]) {
																cube(size = [12, 10.4, 0.05]);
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
															translate(v = [-6, -35.9, 13.899494936611665]) {
																cube(size = [12, 10.4, 0.05]);
															}
															translate(v = [-6, -44.44077828927736, 54.45]) {
																cube(size = [12, 10.4, 0.05]);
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
															translate(v = [-6, -44.451309327393815, 54.5]) {
																cube(size = [12, 10.4, 0.05]);
															}
															translate(v = [-6, -38.12574438790947, 62.45]) {
																cube(size = [12, 2.4, 0.05]);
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
															translate(v = [-6, 25.5, 12.200000000000001]) {
																cube(size = [12, 10.4, 0.05]);
															}
															translate(v = [-6, 25.5, 13.849494936611665]) {
																cube(size = [12, 10.4, 0.05]);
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
															translate(v = [-6, 25.5, 13.899494936611665]) {
																cube(size = [12, 10.4, 0.05]);
															}
															translate(v = [-6, 34.04077828927736, 54.45]) {
																cube(size = [12, 10.4, 0.05]);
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
															translate(v = [-6, 34.05130932739382, 54.5]) {
																cube(size = [12, 10.4, 0.05]);
															}
															translate(v = [-6, 35.72574438790947, 62.45]) {
																cube(size = [12, 2.4, 0.05]);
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
															translate(v = [0, 0, 13.849494936611665]) {
																cylinder(h = 0.05, r = 27.9);
															}
															translate(v = [0, 0, 68.5]) {
																hull() {
																	translate(v = [-34.0, 34.0, 0]) {
																		cylinder(h = 0.05, r = 5.4);
																	}
																	translate(v = [34.0, 34.0, 0]) {
																		cylinder(h = 0.05, r = 5.4);
																	}
																	translate(v = [-34.0, -34.0, 0]) {
																		cylinder(h = 0.05, r = 5.4);
																	}
																	translate(v = [34.0, -34.0, 0]) {
																		cylinder(h = 0.05, r = 5.4);
																	}
																}
															}
														}
														union();
													}
												}
											}
										}
										translate(v = [0, 0, 7.000000000000001]) {
											cylinder(h = 2.4, r = 29.7);
										}
										translate(v = [0, 0, 7.000000000000001]) {
											cylinder(h = 6.8994949366116645, r = 27.9);
										}
									}
									union() {
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, 0]) {
												hull() {
													difference() {
														union() {
															translate(v = [0, 0, 13.849494936611665]) {
																cylinder(h = 0.05, r = 23.5);
															}
															translate(v = [0, 0, 68.5]) {
																hull() {
																	translate(v = [-34.0, 34.0, 0]) {
																		cylinder(h = 0.05, r = 3);
																	}
																	translate(v = [34.0, 34.0, 0]) {
																		cylinder(h = 0.05, r = 3);
																	}
																	translate(v = [-34.0, -34.0, 0]) {
																		cylinder(h = 0.05, r = 3);
																	}
																	translate(v = [34.0, -34.0, 0]) {
																		cylinder(h = 0.05, r = 3);
																	}
																}
															}
														}
														union();
													}
												}
											}
										}
										translate(v = [-6.05, -32.384534130192606, 16.200000000000003]) {
											rotate(a = [0, 90, 0]) {
												cylinder(h = 12.1, r = 1.7);
											}
										}
										translate(v = [-6.05, 32.384534130192606, 16.200000000000003]) {
											rotate(a = [0, 90, 0]) {
												cylinder(h = 12.1, r = 1.7);
											}
										}
										translate(v = [-6.05, -39.60882627807776, 50.5]) {
											rotate(a = [0, 90, 0]) {
												cylinder(h = 12.1, r = 1.7);
											}
										}
										translate(v = [-6.05, 39.60882627807776, 50.5]) {
											rotate(a = [0, 90, 0]) {
												cylinder(h = 12.1, r = 1.7);
											}
										}
										translate(v = [0, 0, 6.950000000000001]) {
											cylinder(h = 6.999494936611664, r = 23.5);
										}
										translate(v = [0, 0, 68.5]) {
											hull() {
												translate(v = [-34.0, 34.0, 0]) {
													cylinder(h = 3.05, r = 3);
												}
												translate(v = [34.0, 34.0, 0]) {
													cylinder(h = 3.05, r = 3);
												}
												translate(v = [-34.0, -34.0, 0]) {
													cylinder(h = 3.05, r = 3);
												}
												translate(v = [34.0, -34.0, 0]) {
													cylinder(h = 3.05, r = 3);
												}
											}
										}
										translate(v = [0, -109.8, -0.05]) {
											cube(size = [109.8, 219.6, 72.1]);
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
		translate(v = [-31.35, 0, 66.1]) {
			rotate(a = [180, -90, 0]) {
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
			}
		}
		translate(v = [0, 0, 0.5]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [0, 0, 71.5]) {
							rotate(a = [180, 0, 180]) {
								difference() {
									union() {
										translate(v = [0, 0, 68.5]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														hull() {
															translate(v = [-45.0, 45.0, 0]) {
																cylinder(h = 3, r = 7);
															}
															translate(v = [45.0, 45.0, 0]) {
																cylinder(h = 3, r = 7);
															}
															translate(v = [-45.0, -45.0, 0]) {
																cylinder(h = 3, r = 7);
															}
															translate(v = [45.0, -45.0, 0]) {
																cylinder(h = 3, r = 7);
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
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, 0]) {
												hull() {
													difference() {
														union() {
															translate(v = [-6, -35.9, 12.200000000000001]) {
																cube(size = [12, 10.4, 0.05]);
															}
															translate(v = [-6, -35.9, 13.849494936611665]) {
																cube(size = [12, 10.4, 0.05]);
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
															translate(v = [-6, -35.9, 13.899494936611665]) {
																cube(size = [12, 10.4, 0.05]);
															}
															translate(v = [-6, -44.44077828927736, 54.45]) {
																cube(size = [12, 10.4, 0.05]);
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
															translate(v = [-6, -44.451309327393815, 54.5]) {
																cube(size = [12, 10.4, 0.05]);
															}
															translate(v = [-6, -38.12574438790947, 62.45]) {
																cube(size = [12, 2.4, 0.05]);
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
															translate(v = [-6, 25.5, 12.200000000000001]) {
																cube(size = [12, 10.4, 0.05]);
															}
															translate(v = [-6, 25.5, 13.849494936611665]) {
																cube(size = [12, 10.4, 0.05]);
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
															translate(v = [-6, 25.5, 13.899494936611665]) {
																cube(size = [12, 10.4, 0.05]);
															}
															translate(v = [-6, 34.04077828927736, 54.45]) {
																cube(size = [12, 10.4, 0.05]);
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
															translate(v = [-6, 34.05130932739382, 54.5]) {
																cube(size = [12, 10.4, 0.05]);
															}
															translate(v = [-6, 35.72574438790947, 62.45]) {
																cube(size = [12, 2.4, 0.05]);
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
															translate(v = [0, 0, 13.849494936611665]) {
																cylinder(h = 0.05, r = 27.9);
															}
															translate(v = [0, 0, 68.5]) {
																hull() {
																	translate(v = [-34.0, 34.0, 0]) {
																		cylinder(h = 0.05, r = 5.4);
																	}
																	translate(v = [34.0, 34.0, 0]) {
																		cylinder(h = 0.05, r = 5.4);
																	}
																	translate(v = [-34.0, -34.0, 0]) {
																		cylinder(h = 0.05, r = 5.4);
																	}
																	translate(v = [34.0, -34.0, 0]) {
																		cylinder(h = 0.05, r = 5.4);
																	}
																}
															}
														}
														union();
													}
												}
											}
										}
										translate(v = [0, 0, 7.000000000000001]) {
											cylinder(h = 2.4, r = 29.7);
										}
										translate(v = [0, 0, 7.000000000000001]) {
											cylinder(h = 6.8994949366116645, r = 27.9);
										}
									}
									union() {
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, 0]) {
												hull() {
													difference() {
														union() {
															translate(v = [0, 0, 13.849494936611665]) {
																cylinder(h = 0.05, r = 23.5);
															}
															translate(v = [0, 0, 68.5]) {
																hull() {
																	translate(v = [-34.0, 34.0, 0]) {
																		cylinder(h = 0.05, r = 3);
																	}
																	translate(v = [34.0, 34.0, 0]) {
																		cylinder(h = 0.05, r = 3);
																	}
																	translate(v = [-34.0, -34.0, 0]) {
																		cylinder(h = 0.05, r = 3);
																	}
																	translate(v = [34.0, -34.0, 0]) {
																		cylinder(h = 0.05, r = 3);
																	}
																}
															}
														}
														union();
													}
												}
											}
										}
										translate(v = [-6.05, -32.384534130192606, 16.200000000000003]) {
											rotate(a = [0, 90, 0]) {
												cylinder(h = 12.1, r = 1.7);
											}
										}
										translate(v = [-6.05, 32.384534130192606, 16.200000000000003]) {
											rotate(a = [0, 90, 0]) {
												cylinder(h = 12.1, r = 1.7);
											}
										}
										translate(v = [-6.05, -39.60882627807776, 50.5]) {
											rotate(a = [0, 90, 0]) {
												cylinder(h = 12.1, r = 1.7);
											}
										}
										translate(v = [-6.05, 39.60882627807776, 50.5]) {
											rotate(a = [0, 90, 0]) {
												cylinder(h = 12.1, r = 1.7);
											}
										}
										translate(v = [0, 0, 6.950000000000001]) {
											cylinder(h = 6.999494936611664, r = 23.5);
										}
										translate(v = [0, 0, 68.5]) {
											hull() {
												translate(v = [-34.0, 34.0, 0]) {
													cylinder(h = 3.05, r = 3);
												}
												translate(v = [34.0, 34.0, 0]) {
													cylinder(h = 3.05, r = 3);
												}
												translate(v = [-34.0, -34.0, 0]) {
													cylinder(h = 3.05, r = 3);
												}
												translate(v = [34.0, -34.0, 0]) {
													cylinder(h = 3.05, r = 3);
												}
											}
										}
										translate(v = [0, -109.8, -0.05]) {
											cube(size = [109.8, 219.6, 72.1]);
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
		translate(v = [31.35, 0, 66.1]) {
			rotate(a = [180, -90, 180]) {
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
			}
		}
		translate(v = [0, 0, 0]) {
			rotate(a = [0, 0, 0]) {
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
			}
		}
	}
	union();
}
