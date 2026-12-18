function problema_8_30()
  % Problema 8.30 (Alexander y Sadiku, 3.ª ed., sección 8.5): capacitancia y tipo de respuesta a partir de vC e iL.
  s1 = -2000;  s2 = -4000;
  C = 3e-3 / (-s1 * 10);
  if s1 ~= s2
    tipo_de_respuesta = 'sobreamortiguado';
  else
    tipo_de_respuesta = 'críticamente amortiguado';
  end
  imprimir({'a) C [µF]', C * 1e6; 'b) caso', tipo_de_respuesta});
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
