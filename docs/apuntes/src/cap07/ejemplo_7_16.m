function ejemplo_7_16()
  % Ejemplo 7.16 (Alexander y Sadiku, 3.ª ed., sección 7.7, p. 288): capacitor en la salida de un amplificador inversor.
  % Inversor (20 kΩ, 50 kΩ) con vi = 2u(t); 10 kΩ hasta vo, con 10 kΩ y 2 µF a tierra.
  % Respuesta del libro: vo(t) = 2.5(e^(−100t) − 1)u(t) V.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  v_salida = -50e3 / 20e3 * 2;   % salida del inversor para t > 0
  V_Th = v_salida * 10e3 / (10e3 + 10e3);
  R_Th = par([10e3, 10e3]);
  tau = R_Th * 2e-6;
  printf('V_Th = %.6g V\n', V_Th);
  printf('R_Th = %.6g kΩ\n', R_Th / 1e3);
  printf('τ = %.6g s\n', tau);
  printf('vo(t) = %s V\n', sprintf('$%.4g(e^{-%.4gt} - 1)u(t)$', -V_Th, 1 / tau));
  printf('vo(∞) = %.6g V\n', V_Th);
end
