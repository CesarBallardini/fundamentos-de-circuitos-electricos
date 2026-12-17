function ejemplo_2_12()
  % Ejemplo 2.12 (Alexander y Sadiku, 3.ª ed., sección 2.6): serie, paralelo y divisores (figura 2.42a).
  % Planteo MNA: incógnitas [vs; va; iV]; la reducción del libro se calcula aparte y da el mismo resultado.
  % Respuesta del libro: vo = 4 V, io = 4/3 A, potencia en el resistor de 3 Ω: 5.333 W.
  A = [ 1/4, -1/4,             1;    % nodo s
       -1/4,  1/4 + 1/6 + 1/3, 0;    % nodo a
        1,    0,               0];   % fuente: vs = 12
  b = [0; 0; 12];
  x = A \ b;
  vs = x(1); va = x(2); iV = x(3);
  vo = va; io = vo/3;
  P = [(vs - va)^2/4, va^2/6, va^2/3, vs*iV];   % R 4 Ω, R 6 Ω, R 3 Ω, fuente de 12 V
  suma = round(sum(P)*1e9)/1e9 + 0;             % sin el ruido de redondeo (ni -0)
  % Reducción del libro: 6 ∥ 3 = 2 Ω, divisor de tensión y divisor de corriente.
  r_par = 6*3/(6 + 3);
  i_red = 12/(4 + r_par);
  printf('vo = %.6g V\n', vo);
  printf('io = %.6g A\n', io);
  printf('p3 = %.6g W\n', P(3));
  printf('vo por reducción = %.6g V\n', r_par/(r_par + 4)*12);
  printf('io por reducción = %.6g A\n', 6/(6 + 3)*i_red);
  printf('suma de potencias absorbidas = %.6g W\n', suma);
end
