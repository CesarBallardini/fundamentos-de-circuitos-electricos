function ejemplo_7_15()
  % Ejemplo 7.15 (Alexander y Sadiku, 3.ª ed., sección 7.7, pp. 286–287): capacitor en la realimentación.
  % 3 V, 10 kΩ e interruptor al nodo v1 (20 kΩ a tierra) en la entrada +; 20 kΩ a tierra y 50 kΩ ∥ 1 µF.
  % Respuesta del libro: vo(t) = 7 − 5e^(−20t) V para t > 0.
  v1 = 3 * 20e3 / (10e3 + 20e3);   % divisor de la entrada
  vo0 = v1;                        % capacitor descargado: seguidor
  vo_inf = v1 * (1 + 50e3 / 20e3); % capacitor abierto: no inversor
  tau = 50e3 * 1e-6;
  printf('vo(0+) = %.6g V\n', vo0);
  printf('vo(∞) = %.6g V\n', vo_inf);
  printf('τ = %.6g s\n', tau);
  printf('vo(t) = %s V\n', sprintf('$%.4g - %.4ge^{-%.4gt}$', vo_inf, vo_inf - vo0, 1 / tau));
end
