function problema_8_22()
  % Problema 8.22 (Alexander y Sadiku, 3.ª ed., sección 8.4): C y L a partir de la ecuación característica.
  R = 2e3;
  C = 1 / (100 * R);
  L = 1 / (1e6 * C);
  imprimir({'C [µF]', C * 1e6; 'L [H]', L});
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
