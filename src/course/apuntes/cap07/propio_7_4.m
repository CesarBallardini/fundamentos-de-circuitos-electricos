function propio_7_4()
  % Ejemplo propio 7.4: la precarga del enlace de cd de un convertidor.
  % 800 V cargan 10 mF a través de 20 Ω hasta el 95 %.
  % Resultados de los apuntes: τ = 0.2 s, 40 A, 0.599 s; 2888 J en el capacitor, 3192 J en el resistor y 6080 J de la batería.
  Vs = 800; R = 20; C = 10e-3;
  tau = R * C;
  t95 = tau * log(20);
  v95 = 0.95 * Vs;
  printf('τ = %.6g s\n', tau);
  printf('I máx = %.6g A\n', Vs / R);
  printf('t95 = %.6g s\n', t95);
  printf('W del capacitor = %.6g J\n', 0.5 * C * v95^2);
  printf('W del resistor = %.6g J\n', 0.5 * C * Vs^2 * (1 - exp(-2 * t95 / tau)));
  printf('W de la batería = %.6g J\n', Vs * C * v95);
end
