function ejemplo_14_8()
  % Ejemplo 14.8 (Alexander y Sadiku, 3.ª ed., sección 14.6, p. 636): un circuito resonante en paralelo de alta Q.
  % RLC en paralelo: R = 8 kΩ, L = 0.2 mH, C = 8 µF, con la fuente de 10 V de pico sobre R (figura 14.27).
  % Respuesta del libro (corregida): ω0 = 25 krad/s, Q = 1600, B = 15.625, ω1 = 24 992, ω2 = 25 008 rad/s;
  % P = 6.25 mW en ω0, ω1 y ω2.
  R = 8e3;
  L = 0.2e-3;
  C = 8e-6;
  Vm = 10;
  omega0 = 1 / sqrt(L * C);
  Q = R / (omega0 * L);
  B = omega0 / Q;
  P = Vm^2 / (2 * R);   % la fuente está sobre R
  printf('ω0 = %.6g krad/s\n', omega0 / 1e3);
  printf('Q = %.6g\n', Q);
  printf('B = %.6g rad/s\n', B);
  printf('ω1 = %.6g rad/s\n', omega0 - B / 2);
  printf('ω2 = %.6g rad/s\n', omega0 + B / 2);
  printf('P en ω0 = %.6g mW\n', P * 1e3);
  printf('P en ω1 y ω2 = %.6g mW\n', P * 1e3);
end
