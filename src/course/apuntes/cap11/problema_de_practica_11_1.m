function problema_de_practica_11_1()
  % Problema de práctica 11.1 (Alexander y Sadiku, 3.ª ed., sección 11.2, p. 461): potencia instantánea y promedio.
  % i(t) = 15 sen(10t + 60°) = 15 cos(10t − 30°); p(t) = ½VmIm cos(θv − θi) + ½VmIm cos(2ωt + θv + θi).
  % Respuesta del libro: p(t) = 385.7 + 600 cos(20t − 10°) W, P = 385.7 W.
  Vm = 80; theta_v = 20;        % V, °
  Im = 15; theta_i = 60 - 90;   % A, °
  w = 10;                       % rad/s
  mitad = Vm * Im / 2;
  printf('P = %.6g W\n', mitad * cosd(theta_v - theta_i));
  printf('p(t) amplitud = %.6g W\n', mitad);
  printf('p(t) frecuencia = %.6g rad/s\n', 2 * w);
  printf('p(t) fase = %.6g °\n', theta_v + theta_i);
end
