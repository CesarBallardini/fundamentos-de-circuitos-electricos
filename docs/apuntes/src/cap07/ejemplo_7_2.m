function ejemplo_7_2()
  % Ejemplo 7.2 (Alexander y Sadiku, 3.ª ed., sección 7.2, pp. 258–259): descarga al abrir un interruptor.
  % 20 V, 3 Ω e interruptor que se abre en t = 0; 9 Ω a tierra; 1 Ω hasta C = 20 mF (v).
  % Respuesta del libro: v(t) = 15e^(−5t) V para t ≥ 0 y wC(0) = 2.25 J.
  C = 20e-3;
  v0 = 20 * 9 / (3 + 9);   % capacitor abierto: divisor de tensión
  tau = (1 + 9) * C;
  w0 = 0.5 * C * v0^2;
  printf('v(0) = %.6g V\n', v0);
  printf('τ = %.6g s\n', tau);
  printf('v(t) = %s V\n', sprintf('$%.4ge^{-%.4gt}$', v0, 1 / tau));
  printf('wC(0) = %.6g J\n', w0);
end
