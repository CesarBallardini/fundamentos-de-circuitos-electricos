function problema_8_31()
  % Problema 8.31 (Alexander y Sadiku, 3.ª ed., sección 8.5): valores iniciales con una fuente de corriente que entra.
  il0 = 50 / (40 + 10);
  vc0 = 50 - 10 * il0;
  vl0 = vc0 + 40 * (2 - il0);
  imprimir({'vL(0+) [V]', vl0; 'vC(0+) [V]', vc0});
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
