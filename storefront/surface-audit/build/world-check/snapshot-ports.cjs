"use strict";
var __defProp = Object.defineProperty;
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __hasOwnProp = Object.prototype.hasOwnProperty;
var __export = (target, all) => {
  for (var name in all)
    __defProp(target, name, { get: all[name], enumerable: true });
};
var __copyProps = (to, from, except, desc) => {
  if (from && typeof from === "object" || typeof from === "function") {
    for (let key of __getOwnPropNames(from))
      if (!__hasOwnProp.call(to, key) && key !== except)
        __defProp(to, key, { get: () => from[key], enumerable: !(desc = __getOwnPropDesc(from, key)) || desc.enumerable });
  }
  return to;
};
var __toCommonJS = (mod) => __copyProps(__defProp({}, "__esModule", { value: true }), mod);

// ../../../../../../Documents/pajama-studio/mini-world/web/ports.js
var ports_exports = {};
__export(ports_exports, {
  address: () => address,
  coastal: () => coastal,
  meadow: () => meadow,
  mechanical: () => mechanical,
  nameOf: () => nameOf,
  ports: () => ports,
  provinces: () => provinces
});
module.exports = __toCommonJS(ports_exports);

// ../../../../../../Documents/pajama-studio/mini-world/web/towers.json
var towers_default = ["Barber Cape", "Cranberry Sound", "Kite Point", "Thimble Rock", "Twistwater", "Black Ribbon", "Poppy Inlet", "Ember Rise", "Corinth Quay", "Rosehip Cottage", "Oilcan Bank", "Fig Pier", "Red Warehouse", "Two Shoals", "Needle Reef", "Cherry Saucer", "Alder Channel", "Brick Cottage", "Swallow Pier", "Paper Kite", "Mousecliff", "Plover Rock", "Little Ferry", "Gull House", "Tern Caisson", "Covered Walk", "Outer Bar", "White Apple", "Breakwater Inn", "Dipper", "Last Mill", "Shell Bank", "Sugarloaf", "Liquorice", "Scallop Shoal", "Fossil Point", "Cinnamon Dune", "Three Horizons", "Heron Lawn", "Front Porch", "Buoy Lane", "Charcoal Range", "Red Cast", "Robin Shoal", "White Hook", "Copper Kettle", "Amber Keys", "Night Crossing", "Long White", "Oyster Rack", "Shrimping Ground", "Sunwire", "Coral Trees", "Pitch Pine", "Veranda Bay", "Salt Wire", "Sunset Key", "Sea Oats", "Garnet Pier", "Red Library", "White Freighter", "Ember Station", "Apple Shed", "Sparrow Windows", "Shale Head", "Copper Nail", "Checker Ferry", "The Collector", "Coal Barge", "Civic Torch", "Limestone Yard", "Fluted Wharf", "Ruby Bay", "Granite Cottage", "Overlook House", "Low Steps", "Swell Rock", "Portico", "Long Legs", "Sandstone Column", "Bathing Pavilion", "Kipper Stairs", "Cage Point", "Orange Drop", "Chalk Layers", "Town Clock", "Storm Rack", "Harbour Lookout", "Pink Quarry", "Pilots Square", "Tide Palace", "Salt Wedge", "Currant Frame", "Old Warehouse", "Peppermint Strand", "The Belfry", "Scarlet Dune", "Berry House", "Raspberry Edge", "Rosestone"];

// ../../../../../../Documents/pajama-studio/mini-world/web/ports.js
var coastal = "0,1";
var mechanical = "1,0";
var meadow = "1,1";
var ports = {
  "2,-1": "\u91D1\u7A57\u519C\u573A",
  "2,-2": "\u96FE\u9488\u6797",
  "3,-2": "\u56DE\u58F0\u8C37",
  "4,-2": "\u767D\u955C\u76D0\u6E56",
  "4,-1": "\u5E9F\u5F03\u94C1\u8DEF",
  "2,0": "\u957F\u98CE\u539F \xB7 \u897F\u6E21\u53E3",
  "3,0": "\u957F\u98CE\u539F \xB7 \u4E1C\u7BF1\u7AD9",
  [meadow]: "\u98CE\u94C3\u8349\u7538",
  [coastal]: "\u6D77\u5CB8\u706F\u5854\u9547",
  [mechanical]: "\u4E1C\u5CB8\u673A\u4FEE\u6E2F",
  "0,0": "\u94C3\u6E7E\u6E2F"
};
var address = (isle) => isle.center.map((x) => Math.round(x / 96)).join(",");
var provinces = { fir: "\u9488\u53F6\u6797", glen: "\u5C71\u8C37", farm: "\u519C\u573A", salt: "\u76D0\u6E56", rail: "\u65E7\u94C1\u8DEF" };
var nameOf = (isle) => ports[address(isle)] || (isle.province ? provinces[isle.province] + " \xB7 " + address(isle) : towers_default[isle.tower - 1]);
// Annotate the CommonJS export names for ESM import in node:
0 && (module.exports = {
  address,
  coastal,
  meadow,
  mechanical,
  nameOf,
  ports,
  provinces
});
