function ejemplo_2_7()
  % Ejemplo 2.7 (Alexander y Sadiku, 3.ª ed., sección 2.4): LCK con una fuente dependiente (figura 2.25).
  % Planteo nodal con la corriente de control io como incógnita más: incógnitas [vo; io].
  % Respuesta del libro: io = 6 A, vo = 24 V. La suma de las potencias absorbidas es cero.
  A = [1/4, -0.5;   % nodo a: vo/4 - 0.5 io = 3
       1/4, -1];    % control: io = vo/4
  b = [3; 0];
  x = A \ b;
  vo = x(1); io = x(2);
  P = [vo^2/4, vo*(-3), vo*(-0.5*io)];   % R 4 Ω, fuente de 3 A, fuente 0.5 io
  suma = round(sum(P)*1e9)/1e9 + 0;      % sin el ruido de redondeo (ni -0)
  printf('io = %.6g A\n', io);
  printf('vo = %.6g V\n', vo);
  printf('suma de potencias absorbidas = %.6g W\n', suma);
end
