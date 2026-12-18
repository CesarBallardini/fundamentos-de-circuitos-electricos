function ejemplo_6_7()
  % Ejemplo 6.7 (Alexander y Sadiku, 3.ª ed., sección 6.3, p. 225): tensiones en una red serie-paralelo de capacitores.
  % Figura 6.18: 20 mF, 30 mF y (40 mF || 20 mF) en serie con 30 V; carga común q = Ceq 30 V.
  % Respuesta del libro: Ceq = 10 mF, q = 0.3 C, v1 = 15 V, v2 = 10 V y v3 = 5 V.
  C1 = 20e-3; C2 = 30e-3; C3 = 40e-3 + 20e-3;   % F (el tercero es el paralelo)
  Ceq = 1 / (1 / C1 + 1 / C2 + 1 / C3);
  q = Ceq * 30;                                 % C, la misma en los tres bloques
  printf('Ceq = %.6g mF\n', Ceq * 1e3);
  printf('q = %.6g C\n', q);
  printf('v1 = %.6g V\n', q / C1);
  printf('v2 = %.6g V\n', q / C2);
  printf('v3 = %.6g V\n', q / C3);
end
