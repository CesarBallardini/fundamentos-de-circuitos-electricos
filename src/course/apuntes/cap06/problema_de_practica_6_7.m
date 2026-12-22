function problema_de_practica_6_7()
  % Problema de práctica 6.7 (Alexander y Sadiku, 3.ª ed., sección 6.3, p. 225): tensiones en una red serie-paralelo.
  % Figura 6.20: 40 µF en serie con [20 || (60 serie 30)], 60 V; reparto de la carga.
  % Respuesta del libro: v1 = 30 V, v2 = 30 V, v3 = 10 V, v4 = 20 V.
  serie = @(a, b) a * b / (a + b);
  Cs = serie(60e-6, 30e-6);     % F, rama de 60 y 30 µF
  Cp = 20e-6 + Cs;              % F, paralelo con 20 µF
  Ceq = serie(40e-6, Cp);       % F
  q = Ceq * 60;                 % C, carga del capacitor de 40 µF
  v1 = q / 40e-6;
  v2 = 60 - v1;                 % tensión del paralelo
  q34 = Cs * v2;                % C, carga de la rama de 60 y 30 µF
  printf('Ceq = %.6g µF\n', Ceq * 1e6);
  printf('q = %.6g µC\n', q * 1e6);
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('v3 = %.6g V\n', q34 / 60e-6);
  printf('v4 = %.6g V\n', q34 / 30e-6);
end
