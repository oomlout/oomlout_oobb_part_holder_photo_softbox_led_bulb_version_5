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
															translate(v = [-6, -35.9, 12.2]) {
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
															translate(v = [-6, 25.5, 12.2]) {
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
										translate(v = [0, 0, 7.7]) {
											cylinder(h = 6.199494936611665, r = 27.9);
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
										translate(v = [-36.9, -62.034534130192604, 7.65]) {
											cube(size = [33.9, 33.9, 12.8]);
										}
										translate(v = [-36.9, 28.134534130192606, 7.65]) {
											cube(size = [33.9, 33.9, 12.8]);
										}
										translate(v = [-6.05, -32.384534130192606, 16.2]) {
											rotate(a = [0, 90, 0]) {
												cylinder(h = 12.1, r = 1.7);
											}
										}
										translate(v = [-6.05, 32.384534130192606, 16.2]) {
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
										translate(v = [0, 0, 7.65]) {
											cylinder(h = 6.299494936611665, r = 23.5);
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
		translate(v = [-21.354624791833732, -21.354624791833732, 61.9]) {
			rotate(a = [225, -90, 0]) {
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
															translate(v = [-6, -35.9, 12.2]) {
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
															translate(v = [-6, 25.5, 12.2]) {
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
										translate(v = [0, 0, 7.7]) {
											cylinder(h = 6.199494936611665, r = 27.9);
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
										translate(v = [-36.9, -62.034534130192604, 7.65]) {
											cube(size = [33.9, 33.9, 12.8]);
										}
										translate(v = [-36.9, 28.134534130192606, 7.65]) {
											cube(size = [33.9, 33.9, 12.8]);
										}
										translate(v = [-6.05, -32.384534130192606, 16.2]) {
											rotate(a = [0, 90, 0]) {
												cylinder(h = 12.1, r = 1.7);
											}
										}
										translate(v = [-6.05, 32.384534130192606, 16.2]) {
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
										translate(v = [0, 0, 7.65]) {
											cylinder(h = 6.299494936611665, r = 23.5);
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
		translate(v = [21.354624791833732, 21.354624791833732, 61.9]) {
			rotate(a = [225, -90, 180]) {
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
