function problema_8_15()
  % Problema 8.15 (Alexander y Sadiku, 3.ª ed., sección 8.3): R, L y C a partir de las respuestas.
  s1 = -20;  s2 = -10;
  C = 40e-3 / (-10 * s1);
  L = 1 / (s1 * s2 * C);
  R = -(s1 + s2) * L;
  imprimir({'R [Ω]', R; 'L [H]', L; 'C [µF]', C * 1e6});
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
