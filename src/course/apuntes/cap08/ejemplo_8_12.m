function ejemplo_8_12()
  % Ejemplo 8.12 (Alexander y Sadiku, 3.ª ed., sección 8.9, pp. 346–348): un pulso en un RLC serie.
  % Pulso de 12 V entre 0 y 2 s; 60 ohm, 60 ohm a tierra, 3 H y 1/27 F. Thevenin de 6 V y 30 ohm.
  % Respuesta del libro: A1 = -6.75, A2 = 0.75; v(1) = 3.517 V (errata: -3.552), v(2) = 5.086, v(3) = 2.147, v(4) = 0.790 V.
  R = 60 * 60 / (60 + 60);  L = 3;  C = 1 / 27;
  v_th = 12 * 60 / (60 + 60);
  alfa = R / (2 * L);
  raiz = sqrt(alfa^2 - 1 / (L * C));
  s1 = -alfa + raiz;  s2 = -alfa - raiz;
  a1 = (0 - s2 * (0 - v_th)) / (s1 - s2);      % 0 < t < 2
  a2 = (0 - v_th) - a1;
  v = @(t) v_th + a1 * exp(s1 * t) + a2 * exp(s2 * t);
  dv2 = s1 * a1 * exp(2 * s1) + s2 * a2 * exp(2 * s2);
  b1 = (dv2 - s2 * v(2)) / (s1 - s2);           % t > 2, sin fuente
  b2 = v(2) - b1;
  w = @(t) b1 * exp(s1 * (t - 2)) + b2 * exp(s2 * (t - 2));
  imprimir({'A1 [V]', a1; 'A2 [V]', a2; 'v(1 s) [V]', v(1); 'v(2 s) [V]', v(2); 'v(3 s) [V]', w(3); ...
            'v(4 s) [V]', w(4)});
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
