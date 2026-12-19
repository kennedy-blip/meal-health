export const DB_NAME='meal-hearth';export const DB_VERSION=1;
export function createSchema(db,tx){if(!db.objectStoreNames.contains('recipes')){const s=db.createObjectStore('recipes',{keyPath:'id'});s.createIndex('byTitle','titleLower');s.createIndex('byUpdated','updatedMs')}
 if(!db.objectStoreNames.contains('plans')){const s=db.createObjectStore('plans',{keyPath:'id'});s.createIndex('byKind','kind');s.createIndex('byPlanDay',['planId','dayIndex']);s.createIndex('byRecipe','recipeId')}
 if(!db.objectStoreNames.contains('pantry')){const s=db.createObjectStore('pantry',{keyPath:'id'});s.createIndex('byName','normalizedName')}
 if(!db.objectStoreNames.contains('lists')){const s=db.createObjectStore('lists',{keyPath:'id'});s.createIndex('byKind','kind');s.createIndex('byList','listId')}
 if(!db.objectStoreNames.contains('vaultState')){const s=db.createObjectStore('vaultState',{keyPath:'key'});s.createIndex('byKind','kind')}}
