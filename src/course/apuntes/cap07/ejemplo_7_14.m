function ejemplo_7_14()
  % Ejemplo 7.14 (Alexander y Sadiku, 3.ª ed., sección 7.7, pp. 285–286): capacitor en la entrada de un inversor.
  % C = 5 µF (v(0) = 3 V) del nodo 1 (20 kΩ a tierra) a la tierra virtual; Rf = 80 kΩ.
  % Respuesta del libro: vo(t) = 12e^(−10t) V para t > 0 (v = 3e^(−10t) V).
  C = 5e-6; v0 = 3; R1 = 20e3; Rf = 80e3;
  tau = R1 * C;
  vo0 = -Rf * (-v0 / R1);   % C dv/dt pasa entera por Rf
  k = 1 / tau;
  printf('τ = %.6g s\n', tau);
  printf('v(t) = %s V\n', sprintf('$%.4ge^{-%.4gt}$', v0, k));
  printf('vo(t) = %s V\n', sprintf('$%.4ge^{-%.4gt}$', vo0, k));
  printf('vo(0+) = %.6g V\n', vo0);
end
