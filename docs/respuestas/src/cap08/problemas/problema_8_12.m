function problema_8_12()
  % Problema 8.12 (Alexander y Sadiku, 3.ª ed., sección 8.3): capacitancia para cada tipo de respuesta.
  R = 20;  L = 0.6;
  c_critico = 4 * L / R^2 * 1e3;   % mF
  imprimir({'C crítico [mF]', c_critico; 'a) sobreamortiguado', sprintf('C > %g mF', c_critico); ...
            'b) críticamente amortiguado', sprintf('C = %g mF', c_critico); ...
            'c) subamortiguado', sprintf('C < %g mF', c_critico)});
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
