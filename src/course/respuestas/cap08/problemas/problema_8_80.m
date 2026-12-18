function problema_8_80()
  % Problema 8.80 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): L y C de un RLC serie sobreamortiguado.
  R = 50e3;
  s1 = -1 / 0.1e-3;  s2 = -1 / 0.5e-3;
  L = R / -(s1 + s2);
  C = 1 / (s1 * s2 * L);
  imprimir({'L [H]', L; 'C [nF]', C * 1e9});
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
