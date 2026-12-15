function problema_8_13()
  % Problema 8.13 (Alexander y Sadiku, 3.ª ed., sección 8.3): resistencia para amortiguamiento crítico.
  L = 4;  C = 0.01;
  req = 2 * sqrt(L / C);
  resistencia = 60 * req / (60 - req);
  imprimir({'Req [Ω]', req; 'R [Ω]', resistencia});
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
