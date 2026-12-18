function problema_8_23()
  % Problema 8.23 (Alexander y Sadiku, 3.ª ed., sección 8.4): capacitancia para un coeficiente de amortiguamiento dado.
  R = 10;  L = 0.5;
  alfa = 1;
  total = 1 / (2 * R * alfa);
  imprimir({'C [mF]', (total - 10e-3) * 1e3; 'ω0 [rad/s]', 1 / sqrt(L * total)});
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
