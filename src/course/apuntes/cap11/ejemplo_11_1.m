function ejemplo_11_1()
  % Ejemplo 11.1 (Alexander y Sadiku, 3.ª ed., sección 11.2, p. 461): potencia instantánea y promedio de una red pasiva.
  % p(t) = ½VmIm cos(θv − θi) + ½VmIm cos(2ωt + θv + θi); el término constante es P.
  % Respuesta del libro: p(t) = 344.2 + 600 cos(754t + 35°) W, P = 344.2 W (600 cos 55° = 344.15, redondeado).
  Vm = 120; Im = 10;               % amplitudes de pico [V], [A]
  theta_v = 45; theta_i = -10;     % fases [°]
  omega = 377;                     % rad/s
  P = 0.5 * Vm * Im * cosd(theta_v - theta_i);
  printf('P = %.6g W\n', P);
  printf('p(t) amplitud = %.6g W\n', 0.5 * Vm * Im);
  printf('p(t) frecuencia = %.6g rad/s\n', 2 * omega);
  printf('p(t) fase = %.6g °\n', theta_v + theta_i);
end
