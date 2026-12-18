function ejemplo_2_13()
  % Ejemplo 2.13 (Alexander y Sadiku, 3.ª ed., sección 2.6): divisor de corriente y balance de potencia
  % (figura 2.44a). Planteo nodal en unidades del SI: incógnitas [vt; vm]; el divisor del libro da el mismo resultado.
  % Respuesta del libro: vo = 180 V; la fuente entrega 5.4 W; 12 kΩ: 1.2 W, 6 kΩ: 0.6 W, 9 kΩ: 3.6 W.
  A = [1/9e3 + 1/6e3, -1/6e3;            % nodo t
       -1/6e3,         1/6e3 + 1/12e3];  % nodo m
  b = [30e-3; 0];
  x = A \ b;
  vt = x(1); vm = x(2);
  i1 = vt/9e3; i2 = (vt - vm)/6e3;
  p9k = vt^2/9e3; p6k = (vt - vm)^2/6e3; p12k = vm^2/12e3;
  p_fuente = vt*30e-3;                                  % potencia que entrega la fuente
  suma = round((p9k + p6k + p12k - p_fuente)*1e9)/1e9 + 0;  % absorbidas; sin el ruido de redondeo (ni -0)
  % Reducción del libro: 6 kΩ + 12 kΩ = 18 kΩ y divisor de corriente con el de 9 kΩ.
  r_serie = 6e3 + 12e3;
  printf('vo = %.6g V\n', vt);
  printf('i1 = %.6g mA\n', 1e3*i1);
  printf('i2 = %.6g mA\n', 1e3*i2);
  printf('i1 por divisor = %.6g mA\n', r_serie/(9e3 + r_serie)*30);
  printf('i2 por divisor = %.6g mA\n', 9e3/(9e3 + r_serie)*30);
  printf('p fuente = %.6g W\n', p_fuente);
  printf('p9k = %.6g W\n', p9k);
  printf('p6k = %.6g W\n', p6k);
  printf('p12k = %.6g W\n', p12k);
  printf('suma de potencias absorbidas = %.6g W\n', suma);
end
