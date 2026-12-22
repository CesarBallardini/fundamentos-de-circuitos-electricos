function problema_de_practica_7_16()
  % Problema de práctica 7.16 (Alexander y Sadiku, 3.ª ed., sección 7.7, p. 289): capacitor a la salida de un amplificador no inversor.
  % Figura 7.62: vi = 2u(t) V; R1 = 20 kΩ, Rf = 40 kΩ; R2 = 10 kΩ a tierra y R3 = 10 kΩ hasta C = 2 µF (vo).
  % Respuesta del libro: vo = 6(1 − e^(−50t))u(t) V.
  vi = 2; R1 = 20e3; Rf = 40e3; R3 = 10e3; C = 2e-6;
  vo_inf = (1 + Rf / R1) * vi;
  tau = R3 * C;
  printf('vo(∞) = %.6g V\n', vo_inf);
  printf('τ = %.6g ms\n', tau * 1e3);
  printf('vo(20 ms) = %.6g V\n', vo_inf * (1 - exp(-20e-3 / tau)));
end
