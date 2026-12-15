function ejemplo_8_4()
  % Ejemplo 8.4 (Alexander y Sadiku, 3.ª ed., sección 8.3, pp. 324–326): un circuito subamortiguado.
  % 10 V y 4 ohm; interruptor que se abre; 0.02 F con 3 ohm, y 6 ohm con 0.5 H. Lazo serie de 9 ohm después.
  % Respuesta del libro: i(t) = e^(-9t)(cos 4.359t + 0.6882 sen 4.359t) A.
  Vs = 10;  R1 = 4;  R3 = 3;  R6 = 6;  L = 0.5;  C = 0.02;
  i0 = Vs / (R1 + R6);
  v0 = R6 * i0;
  R = R3 + R6;
  di0 = (v0 - R * i0) / L;
  alfa = R / (2 * L);
  omega0 = 1 / sqrt(L * C);
  omega_d = sqrt(omega0^2 - alfa^2);
  b1 = i0;
  b2 = (di0 + alfa * i0) / omega_d;
  t = [0.1, 0.2];
  i = exp(-alfa * t) .* (b1 * cos(omega_d * t) + b2 * sin(omega_d * t));
  imprimir({'i(0) [A]', i0; 'v(0) [V]', v0; 'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; 'ωd [rad/s]', omega_d; ...
            'B1 [A]', b1; 'B2 [A]', b2; 'i(0.1 s) [A]', i(1); 'i(0.2 s) [A]', i(2)});
end

function imprimir(r)
  % Imprime cada magnitud de la lista {clave, valor}: «nombre = valor unidad».
  for k = 1:size(r, 1)
    clave = r{k, 1};
    valor = r{k, 2};
    nombre = clave;
    unidad = '';
    j = strfind(clave, ' [');
    if ~isempty(j) && clave(end) == ']'
      nombre = clave(1:j(1) - 1);
      unidad = clave(j(1) + 2:end - 1);
    end
    if ischar(valor)
      texto = valor;
    else
      texto = strjoin(arrayfun(@(x) sprintf('%.6g', x), valor, 'UniformOutput', false), ', ');
    end
    printf('%s\n', deblank([nombre ' = ' texto ' ' unidad]));
  end
end
