function ejemplo_2_15()
  % Ejemplo 2.15 (Alexander y Sadiku, 3.ª ed., sección 2.7): transformación estrella-delta (figura 2.52).
  % Planteo MNA: incógnitas [va; vc; vn; iV], i = -iV; la transformación del libro se calcula aparte.
  % Respuesta del libro: Rab = 9.632 Ω, i = 12.458 A.
  A = [1/12.5 + 1/10 + 1/30, -1/12.5,              -1/10,              1;    % nodo a
       -1/12.5,               1/12.5 + 1/5 + 1/15, -1/5,               0;    % nodo c
       -1/10,                -1/5,                  1/10 + 1/5 + 1/20, 0;    % nodo n
        1,                    0,                    0,                 0];   % fuente: va = 120
  b = [0; 0; 0; 120];
  x = A \ b;
  va = x(1); vc = x(2); vn = x(3); iV = x(4);
  i = -iV;
  P = [(va - vc)^2/12.5, (va - vn)^2/10, (vc - vn)^2/5, vc^2/15, vn^2/20, va^2/30, va*iV];
  suma = round(sum(P)*1e9)/1e9 + 0;   % sin el ruido de redondeo (ni -0)
  % Estrella en n (10 Ω a a, 20 Ω a b, 5 Ω a c) -> delta: cada lado = (suma de productos) / (rama opuesta).
  productos = 10*20 + 20*5 + 5*10;
  r_ab = productos/5; r_ac = productos/20; r_cb = productos/10;   % 70, 17.5 y 35 Ω
  par = @(r1, r2) r1*r2/(r1 + r2);
  r_eq = par(par(12.5, r_ac) + par(15, r_cb), par(30, r_ab));
  printf('R_ab = %.6g Ω\n', 120/i);
  printf('i = %.6g A\n', i);
  printf('R_ab por estrella-delta = %.6g Ω\n', r_eq);
  printf('suma de potencias absorbidas = %.6g W\n', suma);
end
