function problema_de_practica_14_13()
  % Problema de práctica 14.13 (Alexander y Sadiku, 3.ª ed., sección 14.8, p. 648): un rechazabanda activo.
  % B = ω0/Q; ω1ω2 = ω0², ω2 − ω1 = B; C1 = 1/(Rω1) (pasabajas), C2 = 1/(Rω2) (pasaaltas); Rf = K Ri (figura 14.47).
  % Respuesta del libro: C1 = 4.762 nF, C2 = 5.263 nF, Rf = 50 kΩ (errata: los capacitores están intercambiados).
  omega0 = 20e3; Q = 10; K = 5; R = 10e3; Ri = 10e3;
  B = omega0 / Q;
  omega1 = -B / 2 + sqrt(B^2 / 4 + omega0^2);
  omega2 = omega1 + B;
  C1 = 1 / (R * omega1);
  C2 = 1 / (R * omega2);
  h = @(w, c1, c2) K * (1 / (1 + 1j * w * R * c1) + 1j * w * R * c2 / (1 + 1j * w * R * c2));
  printf('ω1 = %.6g krad/s\n', omega1 / 1e3);
  printf('ω2 = %.6g krad/s\n', omega2 / 1e3);
  printf('C1 = %.6g nF\n', C1 * 1e9);
  printf('C2 = %.6g nF\n', C2 * 1e9);
  printf('Rf = %.6g kΩ\n', K * Ri / 1e3);
  printf('|H| en 1 Hz = %.6g\n', abs(h(2 * pi, C1, C2)));
  printf('|H| en ω0 = %.6g\n', abs(h(omega0, C1, C2)));
  printf('|H| en ω0 con los capacitores del libro = %.6g\n', abs(h(omega0, 4.762e-9, 5.263e-9)));
end
