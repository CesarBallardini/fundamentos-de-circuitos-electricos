function ejemplo_16_14()
  % Ejemplo 16.14 (Alexander y Sadiku, 3.ª ed., sección 16.6, pp. 739–740): estabilidad de un filtro activo.
  % H(s) = k/[s^2 + (4 - k)s + 1]: estable si 4 - k > 0.
  % Respuesta del libro: k < 4; con k = 4, polos +-j1; con k = 5, polos 0.5 +- j0.866.
  polos = @(k) roots([1, 4 - k, 1]);
  p4 = polos(4); p4 = p4(imag(p4) > 0);
  p5 = polos(5); p5 = p5(imag(p5) > 0);
  k_limite = roots([-1 4]);            % b = 4 - k se anula
  printf('k límite = %.6g\n', k_limite);
  printf('Im p, k de 4 = %.6g rad/s\n', imag(p4));
  printf('Re p, k de 5 = %.6g 1/s\n', real(p5));
  printf('Im p, k de 5 = %.6g rad/s\n', imag(p5));
end
