function problema_de_practica_7_14()
  % Problema de práctica 7.14 (Alexander y Sadiku, 3.ª ed., sección 7.7, p. 286): capacitor en la retroalimentación sin fuente.
  % Figura 7.56: R1 = 10 kΩ a tierra desde la entrada inversora; Rf = 50 kΩ ∥ C = 10 µF hasta la salida; v(0) = 4 V.
  % Respuesta del libro: vo = −4e^(−2t) V, t > 0.
  Rf = 50e3; C = 10e-6; v0 = 4;
  tau = Rf * C;
  printf('τ = %.6g s\n', tau);
  printf('vo(0+) = %.6g V\n', -v0);
  printf('vo(0.5 s) = %.6g V\n', -v0 * exp(-0.5 / tau));
end
